"""What is in cad/kevin-printer.sc, and do the parts it exports match the print files in parts/?

    python tools/checks/solidcraft_design.py cad/kevin-printer.sc [export-folder | --export]

A SolidCraft design file is a zip: document.json (the tree, placements and features), blobs/ (every imported file,
whole, named by its SHA-256) and cache/ (the built model). This reads the zip as it is, nothing is unpacked.

1. Every stored file's hash is its name, so none is damaged.
2. The list: each top-level component, the file it came from, its size, and where it is placed (case frame:
   X out from the bed extrusion's side face, Y forward from the cross piece's front face, Z up from the
   extrusions' underside; row-major 3 x 4, the last column is the shift in mm).
3. The repository is public, "nothing secret": the design's own text and the header of every stored STEP file
   are searched for home-folder paths, e-mail addresses and network addresses.
4. With an export folder (cad/export-stls.ts or a fresh SolidCraft run with --export): each against the print file in parts/, by
   volume and bounding dimensions after undoing the screen tilt. For the FBS set, two X ends, both rear PSU
   parts, both arms and all three camera parts, also sample both surfaces at vertices and face centres.
   Section all four frame bores independently in the installed and print meshes.
   For the X camera use the installed beam datum and check the linked mount and fasteners.

Exit status 1 on any fault."""
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PRINT_FILES = {
    "front-case-base": "parts/front-case/kevin-front-case-bottom.stl",
    "front-shell": "parts/front-case/kevin-front-case-top.stl",
    "rear-base": "parts/rear-case/kevin-rear-case-bottom.stl",
    "rear-shell": "parts/rear-case/kevin-rear-case-top.stl",
    "screen-plate": "parts/screen-mount/kevin-screen-plate.stl",
    "psu-bracket-front": "parts/psu-mount/kevin-psu-bracket-front-M5.stl",
    "psu-bracket-rear": "parts/psu-mount/kevin-psu-bracket-rear-M5.stl",
    "uhp-one-piece-cap": "parts/psu-mount/kevin-psu-front-cap.stl",
    "uhp-rear-shell": "parts/psu-mount/kevin-psu-rear-cap.stl",
    "iec-inlet-panel": "parts/psu-mount/kevin-psu-iec-panel.stl",
    "x-motor-cage-9mm": "parts/x-motor-cage-9mm/kevin-x-motor-cage-9mm.stl",
    "x-idler-14mm-9mm": "parts/x-idler-9mm/kevin-x-idler-9mm-18p8.stl",
    "x-camera-mount": "parts/x-camera/kevin-x-camera-mount.stl",
    "ov5640-back": "parts/x-camera/kevin-ov5640-back.stl",
    "panzer-cover-x1": "parts/x-camera/kevin-ov5640-cover.stl",
    "kevin-fbs-backplate": "parts/eva-fbs-9mm/kevin-fbs-9mm-backplate.stl",
    "kevin-fbs-panel-left": "parts/eva-fbs-9mm/kevin-fbs-9mm-panel-left.stl",
    "kevin-fbs-panel-right": "parts/eva-fbs-9mm/kevin-fbs-9mm-panel-right.stl",
}
LINKS = {
    "../parts/eva-fbs-9mm/kevin-fbs-9mm-backplate.sc",
    "../parts/eva-fbs-9mm/kevin-fbs-9mm-panel-right.sc",
    "../parts/x-idler-9mm/kevin-x-idler-9mm-18p8.sc",
    "../parts/x-motor-cage-9mm/kevin-x-motor-cage-9mm.sc",
    "../parts/front-case/kevin-front-case-bottom.sc", "../parts/front-case/kevin-front-case-top.sc",
    "../parts/rear-case/kevin-rear-case-bottom.sc", "../parts/rear-case/kevin-rear-case-top.sc",
    "../parts/psu-mount/kevin-uhp350-reinforced.sc", "../parts/psu-mount/kevin-uhp350-cap.sc",
    "../parts/psu-mount/kevin-uhp350-rear.sc", "../parts/y-chain/kevin-y-chain.sc",
    "../parts/x-camera/kevin-x-camera-mount.sc",
    "../parts/x-camera/kevin-ov5640-cover.sc",
    "../parts/x-camera/kevin-ov5640-back.sc",
    "references/kevin-2510-references.sc", "references/kevin-4010-references.sc",
}
VOL_TOL = 2e-4        # 0.02 %: a drawn hole is round, the script's is a polygon
SIZE_TOL = 0.02       # mm
SECRET = [
    ("home-folder path", re.compile(rb"(/Users/|/home/|[A-Za-z]:\\\\?Users\\)[^\s\"',)]{1,60}")),
    ("e-mail address", re.compile(rb"[A-Za-z0-9._%+-]{2,}@[A-Za-z0-9-]{2,}\.[A-Za-z]{2,}")),
    # four numbers glued to a letter are a version ("Translation Framework v12.4.0.73"), not an address
    ("network address", re.compile(rb"(?<![\w.])(?:\d{1,3}\.){3}\d{1,3}(?![\d.])")),
]

faults = 0


def fault(text):
    global faults
    faults += 1
    print("  FAULT: " + text)


def row_major(t):
    """SolidCraft keeps a placement as four rows: three axes, then the shift."""
    return [round(t[c][r], 4) + 0.0 for r in range(3) for c in range(4)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("design", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("folder", nargs="?", type=Path, help="assembly-space exports from cad/export-stls.ts")
    mode.add_argument("--export", action="store_true", help="check live links and export in a temporary folder")
    args = parser.parse_args()
    path = args.design.resolve()
    z = zipfile.ZipFile(path)
    infos = {i.filename: i for i in z.infolist()}
    doc = json.loads(z.read("document.json"))
    print("%s: %.1f MB, %d entries, %s, design \"%s\", %s"
          % (os.path.basename(path), os.path.getsize(path) / 1e6, len(infos),
             json.loads(z.read("container.json"))["format"], doc["name"], doc["format"]))

    print("\n1. Stored files against their names")
    blobs = sorted(n for n in infos if n.startswith("blobs/"))
    bad = 0
    for n in blobs:
        h = hashlib.sha256()
        with z.open(n) as f:
            for chunk in iter(lambda: f.read(1 << 20), b""):
                h.update(chunk)
        if h.hexdigest() != os.path.basename(n).split(".")[0]:
            bad += 1
            fault("%s does not hash to its name" % n)
    print("  %d stored files, %.1f MB unpacked, %d with a wrong hash"
          % (len(blobs), sum(infos[n].file_size for n in blobs) / 1e6, bad))

    print("\n2. What the design holds")
    links = [v["path"] for v in doc.get("links", {}).values()]
    if sorted(links) != sorted(LINKS):
        fault("Expected one of each link. Check %s" %
              sorted(rel for rel in LINKS.union(links) if rel not in LINKS or links.count(rel) != 1))
    for rel in sorted(LINKS):
        if not (path.parent / rel).is_file():
            fault("Missing linked design %s" % rel)
    source = {}
    for f in doc["features"]:
        if f["type"] in ("import", "mesh_import"):
            blob = f.get("step_blob") if not f["file"].endswith(".sc") else None
            source[f.get("made_component", f.get("component"))] = (
                f["file"], infos[blob].file_size if blob in infos else None, len(f.get("body_names", [])),
                os.path.basename(blob)[:12] if blob else "")
    place = {}
    for o in doc["occurrences"]:
        if o.get("parent") == 0:
            place.setdefault(o["component"], o["transform"])
    for c in doc["components"]:
        if c.get("parent") != 0:
            continue
        if c["id"] in source:
            name, size, bodies, sha = source[c["id"]]
            kind = "%.1f MB" % (size / 1e6) if size else ("link" if name.endswith(".sc") else "mesh")
            print("  %-42s %-32s %3d bodies %9s  %s" % (c["name"][:42], name, bodies, kind, sha))
        else:
            print("  %-42s %-32s  native" % (c["name"][:42], c.get("metadata", {}).get("part_number", "")))
        if c["id"] in place:
            print("      placed %s" % row_major(place[c["id"]]))
    drawn = [f["name"] for f in doc["features"] if f["type"] not in ("import", "mesh_import")]
    print("  drawn in the design itself: %d features (%s)" % (len(drawn), ", ".join(drawn)))
    hidden = doc["visibility"]
    print("  hidden: %d bodies by name, %d placements" % (len(hidden["hidden_bodies"]),
                                                        len(hidden["hidden_occurrences"])))

    print("\n3. Nothing secret")
    texts = [("document.json", z.read("document.json"))]
    if "cache/model.json" in infos:
        texts.append(("cache/model.json", z.read("cache/model.json")))
    for n in blobs:
        if n.endswith(".step") and infos[n].file_size:
            with z.open(n) as f:
                head = f.read(8192)
            end = head.find(b"ENDSEC")
            texts.append((source_name(doc, n) + " (header)", head[:end if end > 0 else len(head)]))
    hits = 0
    for label, data in texts:
        for what, rx in SECRET:
            for m in rx.finditer(data):
                hits += 1
                fault("%s in %s: %r" % (what, label, m.group(0)[:60]))
    print("  %d texts searched (the design's two, and %d STEP headers): %d hits" % (len(texts), len(texts) - 2, hits))

    if args.export and not faults:
        from x_camera import check_installed
        with tempfile.TemporaryDirectory() as tmp:
            export_assembly(path, Path(tmp))
            compare_exports(Path(tmp))
            check_installed(Path(tmp))
    elif args.folder:
        compare_exports(args.folder)
    print("\n%d faults" % faults)
    sys.exit(1 if faults else 0)


def source_name(doc, blob):
    for f in doc["features"]:
        if f.get("step_blob") == blob:
            return f["file"]
    return blob


def export_assembly(path, folder):
    """Read the saved design without changing links, print faces or source STLs."""
    from x_camera import CAMERA_REFERENCES
    export_bodies(path, folder, {name: name for name in [*PRINT_FILES, *CAMERA_REFERENCES]})


def export_bodies(path, folder, bodies):
    """Export selected occurrences under short filenames in installed coordinates."""
    cli = shutil.which("solidcraft-cli") or "/Applications/SolidCraft.app/Contents/MacOS/solidcraft-cli"
    request, report = folder / "request.json", folder / "report.json"
    commands = [{"command": "component.links", "params": {}}]
    for filename, body in bodies.items():
        commands.append({"command": "file.export", "params": {
            "bodies": [body], "path": str(folder / (filename + ".stl")), "chord": .004,
            "flat_faces": "compact", "curved_faces": "chord"}})
    request.write_text(json.dumps(commands))
    subprocess.run([cli, "run", str(request), "--in", str(path), "--param-check", "strict",
                    "--quiet", "--results", "--json-out", str(report)], check=True)
    links = json.loads(report.read_text())[0]["links"]
    if sorted(link["path"] for link in links) != sorted(LINKS):
        fault("SolidCraft did not resolve the expected links")
    for link in links:
        if not link["found"] or link["changed"]:
            fault("Missing or stale link %s" % link["path"])
    print("  SolidCraft checked %d links" % len(links))


def check_arm_bores(mesh, part, source):
    """Section each 6 mm grip near both faces and midway, in print coordinates."""
    import numpy as np

    # The front prints from Y55 and the rear from Y-104, in opposite directions.
    # Frame screw centres sit at Z15 and Z45 in the idler frame.
    centres = ([(49.1, 14.5), (19.1, 14.5)] if part == 'psu-bracket-front'
               else [(14.65, 10.5), (44.65, 10.5)])
    diameters = []
    for x in (44.1, 47., 49.9):
        section = mesh.section(plane_normal=[1, 0, 0], plane_origin=[x, 0, 0])
        loops = [] if section is None else section.discrete
        for centre in centres:
            matches = [points[:, 1:] for points in loops
                       if np.allclose(points[0], points[-1]) and
                       np.allclose((points.min(0)[1:] + points.max(0)[1:]) / 2, centre, atol=.01)]
            if len(matches) != 1:
                fault(f'{part} {source} missing unique closed frame bore at X{x}, YZ{centre}')
                return
            radii = np.linalg.norm(matches[0] - centre, axis=1)
            if np.max(abs(radii - 2.75)) > .005:
                fault(f'{part} {source} frame bore at X{x}, YZ{centre} outside Ø5.5 ±0.01 mm')
                return
            diameters.extend(np.ptp(matches[0], axis=0))
    print(f'    {source} frame bores at 3 depths each, Ø{min(diameters):.3f}–{max(diameters):.3f} mm')


def surface_error(installed, printed, part):
    """Bound the distance of every vertex and triangle centroid to the other mesh.

    Use the known print rotation. No best-fit alignment or reflection. A matching
    vertex or centroid gives an upper bound. Only resolve more distant samples against
    triangles, since the CAD mesher can split a curved surface differently on export.
    """
    import numpy as np
    import trimesh
    from scipy.spatial import cKDTree

    mounted = installed.copy()
    if part == 'x-motor-cage-9mm':
        mounted.vertices = mounted.vertices[:, [0, 2, 1]] * [-1, 1, 1]
        mounted.apply_translation([181.067863127, -197.697316, 98.975907252])
    elif part == 'x-idler-14mm-9mm':
        mounted.vertices = mounted.vertices[:, [1, 2, 0]] - [-68.025907252, 218.697316, -154.032136873]
    elif part == 'kevin-fbs-backplate':
        mounted.apply_translation([-47.75080174, 73.62858896, -185.19731545])
        mounted.vertices = mounted.vertices[:, [0, 2, 1]] * [1, 1, -1]
    elif part == 'kevin-fbs-panel-right':
        mounted.apply_translation([-91.75080174, 77.12858896, -204.59731545])
        mounted.vertices = mounted.vertices[:, [1, 2, 0]] * [-1, 1, -1]
    elif part == 'kevin-fbs-panel-left':
        mounted.apply_translation([-47.75080174, 103.41975403, -204.59731545])
        mounted.vertices = mounted.vertices[:, [1, 2, 0]]
    elif part not in ('panzer-cover-x1', 'ov5640-back', 'x-camera-mount'):  # Both already in print pose.
        signs = [1, 1, -1] if part == 'psu-bracket-rear' else [1, -1, 1]
        mounted.vertices = mounted.vertices[:, [0, 2, 1]] * signs
        mounted.apply_translation(-mounted.bounds[0])
    if part.startswith('psu-bracket-'):
        check_arm_bores(mounted, part, 'Installed')
        check_arm_bores(printed, part, 'Print STL')
    worst = 0.
    for src, dst in ((mounted, printed), (printed, mounted)):
        for samples, reference in ((src.vertices, dst.vertices),
                                   (src.triangles_center, dst.triangles_center)):
            distances = cKDTree(reference).query(samples)[0]
            indices = np.flatnonzero(distances > .00005)
            for start in range(0, len(indices), 512):
                group = indices[start:start+512]
                distances[group] = trimesh.proximity.closest_point(dst, samples[group])[1]
                if distances[group].max() > .004:
                    return float(distances[group].max())
            worst = max(worst, float(distances.max()))
    return worst


def check_plate(project, meshes):
    """Verify each single-body object in a reviewed Bambu project, in print pose."""
    import xml.etree.ElementTree as ET

    print(f'    {project.name} SHA-256 {hashlib.sha256(project.read_bytes()).hexdigest()}')
    with zipfile.ZipFile(project) as archive:
        root = ET.fromstring(archive.read('3D/3dmodel.model'))
        settings = ET.fromstring(archive.read('Metadata/model_settings.config'))
        names = {o.get('id'): o.find("metadata[@key='name']").get('value')
                 for o in settings.findall('object')}
        items = root.findall('./{*}build/{*}item')
        if (root.get('unit', 'millimeter') != 'millimeter'
                or sorted(names[item.get('objectid')] for item in items) != sorted(meshes)):
            raise ValueError(f'Unexpected units or object list in {project.name}')
        for item in items:
            oid = item.get('objectid')
            name = names[oid]
            component, = root.findall(f"./{{*}}resources/{{*}}object[@id='{oid}']/{{*}}components/{{*}}component")
            source = next(v for k, v in component.items() if k.endswith('}path'))
            model = ET.fromstring(archive.read(source.lstrip('/')))
            if item.get('printable', '1') != '1':
                raise ValueError(f'{name} excluded from plate')
            if name == 'kevin-x-camera-mount.stl':
                check_carrier_supports(archive, model)
            check_plate_mesh(name, meshes[name], model, component, item)


def check_carrier_supports(archive, model):
    """Protect the reviewed Bambu support paint independently of the STL."""
    import numpy as np

    settings = json.loads(archive.read('Metadata/project_settings.config'))
    expected = {'enable_support': '1', 'support_type': 'normal(manual)', 'support_style': 'snug'}
    if any(settings.get(key) != value for key, value in expected.items()):
        fault('Expected manually painted snug supports for the camera carrier')
    vertices = np.array([[float(v.get(k)) for k in 'xyz'] for v in model.findall('.//{*}vertex')])
    vertices -= vertices.min(axis=0)
    triangles = model.findall('.//{*}triangle')
    points = vertices[[[int(t.get(k)) for k in ('v1', 'v2', 'v3')] for t in triangles]]
    normals = np.cross(points[:, 1]-points[:, 0], points[:, 2]-points[:, 0])
    z = points[:, :, 2].mean(axis=1)
    # Only the shoulder and the two shelves need paint. Leave the tie and nut slots clear.
    shelves = ((z > 12) & (z < 25)) | ((z > 42) & (z < 46))
    required = shelves & (normals[:, 2] < -.76*np.linalg.norm(normals, axis=1))
    actual = [t.get('paint_supports', '') for t in triangles]
    if not required.any() or not np.array_equal(actual, np.where(required, '4', '')):
        fault('Camera carrier support paint changed. Review the new Bambu slice.')
    print(f'    Camera shelf support paint checked on {required.sum()} facets')


def check_plate_mesh(name, mesh, model, component, item):
    import numpy as np
    from scipy.spatial import cKDTree

    vertices = np.array([[float(v.get(k)) for k in 'xyz'] for v in model.findall('.//{*}vertex')])
    faces = [[int(f.get(k)) for k in ('v1', 'v2', 'v3')] for f in model.findall('.//{*}triangle')]
    for node in (component, item):
        matrix = np.fromstring(node.get('transform'), sep=' ').reshape(4, 3)
        vertices = vertices @ matrix[:3] + matrix[3]
    # Undo only the XY placement on the plate. Keep the actual height above the bed.
    vertices[:, :2] -= matrix[3, :2]
    # Auto-arrange may rotate an object flat on the plate. Reject tilt, reflection and scale.
    if (not np.allclose(matrix[2], [0, 0, 1], atol=1e-6)
            or not np.allclose(matrix[:3].T @ matrix[:3], np.eye(3), atol=1e-6)
            or np.linalg.det(matrix[:3]) < 0):
        raise ValueError(f'Unexpected plate transform on {name}')
    vertices = vertices @ matrix[:3].T
    actual, expected = vertices[faces], mesh.triangles
    _, index = cKDTree(expected.mean(axis=1)).query(actual.mean(axis=1))
    if actual.shape != expected.shape or len(np.unique(index)) != len(expected):
        fault(f'{name} plate faces differ from the print mesh')
        return
    # A cyclic permutation preserves winding. Reversed faces must fail.
    error = np.minimum.reduce([np.linalg.norm(np.roll(actual, i, axis=1) - expected[index],
                                              axis=2).max(axis=1) for i in range(3)]).max()
    print(f'    {name}, {len(actual)} triangles, maximum corner difference {error:.8f} mm')
    if not np.isfinite(error) or error > .0001:
        fault(f'{name} plate geometry or orientation changed')


def compare_exports(folder):
    import numpy as np
    import trimesh

    print("\n4. Exports against the print files (volume in mm3, box sizes in mm)")
    for part, rel in PRINT_FILES.items():
        mine = folder / (part + ".stl")
        if not os.path.exists(mine):
            fault("no export for %s" % part)
            continue
        a = trimesh.load(mine, force="mesh")
        path = Path(REPO) / rel
        b = trimesh.load(path, force="mesh")
        for m in (a, b):
            m.merge_vertices()
        # The other parts differ from their print poses by axis swaps or flips.
        if part == "screen-plate":
            a.apply_transform(trimesh.transformations.rotation_matrix(np.radians(-25), [1, 0, 0]))
        elif part == 'x-camera-mount':
            from x_camera import mount_in_print_pose
            a = mount_in_print_pose(a)
        elif part == 'panzer-cover-x1':
            from x_camera import cover_in_print_pose
            a = cover_in_print_pose(a)
        elif part == 'ov5640-back':
            from x_camera import back_in_print_pose
            a = back_in_print_pose(a)
        sa, sb = np.sort(a.extents), np.sort(b.extents)
        dv = (a.volume - b.volume) / b.volume
        ds = float(np.abs(sa - sb).max())
        ok = a.is_watertight and b.is_watertight and abs(dv) <= VOL_TOL and ds <= SIZE_TOL
        print("  %-20s export %11.2f  print file %11.2f  %+.4f %%  sizes differ by at most %.3f  closed %s"
              % (part, a.volume, b.volume, dv * 100, ds, a.is_watertight))
        if not ok:
            fault("%s does not match %s" % (part, rel))
        elif part in ('kevin-fbs-backplate', 'kevin-fbs-panel-right', 'kevin-fbs-panel-left',
                      'uhp-rear-shell', 'iec-inlet-panel', 'x-camera-mount', 'panzer-cover-x1', 'ov5640-back',
                      'psu-bracket-front', 'psu-bracket-rear', 'x-idler-14mm-9mm', 'x-motor-cage-9mm'):
            print(f'    {Path(rel).name} SHA-256 {hashlib.sha256((Path(REPO) / rel).read_bytes()).hexdigest()}')
            if part == 'x-idler-14mm-9mm':
                check_plate(path.with_name(path.stem + '-A1-mini.3mf'), {path.name: b})
            elif part == 'psu-bracket-front':
                rear = Path(REPO) / PRINT_FILES['psu-bracket-rear']
                check_plate(path.with_name('kevin-psu-arms-M5-A1-mini.3mf'),
                            {path.name: b, rear.name: trimesh.load(rear)})
            elif part == 'panzer-cover-x1':
                back = Path(REPO) / PRINT_FILES['ov5640-back']
                mount = Path(REPO) / PRINT_FILES['x-camera-mount']
                check_plate(path.with_name('kevin-ov5640-x-fixed-A1-mini.3mf'),
                            {path.name: b, back.name: trimesh.load(back), mount.name: trimesh.load(mount)})
            error = surface_error(a, b, part)
            print(f'    Both directions, vertices and face centres, sampled surface bound {error:.6f} mm')
            if not np.isfinite(error) or error > .004:
                fault(f'{part} differs from the print surface by more than the 0.004 mm export chord')


if __name__ == "__main__":
    main()
