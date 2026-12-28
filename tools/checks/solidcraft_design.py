"""Historical check for 37947a3 (2026-12-26). Use the matching assembly and builds.

What is in cad/kevin-printer.sc, and do the parts it exports match the print files in parts/?

    python tools/checks/solidcraft_design.py cad/kevin-printer.sc [export-folder]

A SolidCraft design file is a zip: document.json (the tree, placements and features), blobs/ (every imported file,
whole, named by its SHA-256) and cache/ (the built model). This reads the zip as it is, nothing is unpacked.

1. Every stored file's hash is its name, so none is damaged.
2. The list: each top-level component, the file it came from, its size, and where it is placed (case frame:
   X out from the bed extrusion's side face, Y forward from the cross piece's front face, Z up from the
   extrusions' underside; row-major 3 x 4, the last column is the shift in mm).
3. The repository is public, "nothing secret": the design's own text and the header of every stored STEP file
   are searched for home-folder paths, e-mail addresses and network addresses.
4. With an export folder (the STLs written by cad/export-stls.ts): each against the print file in parts/, by
   volume and by the three sizes of its box, which do not depend on how the part lies.

Exit status 1 on any fault."""
import hashlib
import json
import os
import re
import sys
import zipfile

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PRINT_FILES = {
    "front-case-bottom": "parts/front-case/kevin-front-case-bottom.stl",
    "front-case-lid": "parts/front-case/kevin-front-case-top.stl",
    "screen-plate": "parts/screen-mount/kevin-screen-plate.stl",
    "rear-case-bottom": "parts/rear-case/kevin-rear-case-bottom.stl",
    "rear-case-lid": "parts/rear-case/kevin-rear-case-top.stl",
    "psu-bracket-front": "parts/psu-mount/kevin-psu-bracket-front.stl",
    "psu-bracket-rear": "parts/psu-mount/kevin-psu-bracket-rear.stl",
    "x-motor-cage-9mm": "parts/x-motor-cage-9mm/kevin-x-motor-cage-9mm.stl",
    "riser-camera-mount": "parts/riser-camera-mount/kevin-riser-camera-mount.stl",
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
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    path = sys.argv[1]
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
    source = {}
    for f in doc["features"]:
        if f["type"] in ("import", "mesh_import"):
            blob = f.get("step_blob")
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
        name, size, bodies, sha = source.get(c["id"], ("(no file)", None, 0, ""))
        print("  %-42s %-32s %3d bodies %9s  %s" % (c["name"][:42], name, bodies,
                                                   "%.1f MB" % (size / 1e6) if size else "mesh", sha))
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
        if n.endswith(".step"):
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

    if len(sys.argv) > 2:
        compare_exports(sys.argv[2])
    print("\n%d faults" % faults)
    sys.exit(1 if faults else 0)


def source_name(doc, blob):
    for f in doc["features"]:
        if f.get("step_blob") == blob:
            return f["file"]
    return blob


def compare_exports(folder):
    import numpy as np
    import trimesh

    print("\n4. Exports against the print files (volume in mm3, box sizes in mm)")
    for part, rel in PRINT_FILES.items():
        mine = os.path.join(folder, "kevin-%s.stl" % part)
        if not os.path.exists(mine):
            fault("no export for %s" % part)
            continue
        a = trimesh.load(mine, force="mesh")
        b = trimesh.load(os.path.join(REPO, rel), force="mesh")
        for m in (a, b):
            m.merge_vertices()
        sa, sb = np.sort(a.extents), np.sort(b.extents)
        dv = (a.volume - b.volume) / b.volume
        ds = float(np.abs(sa - sb).max())
        ok = a.is_watertight and abs(dv) <= VOL_TOL and ds <= SIZE_TOL
        print("  %-20s export %11.2f  print file %11.2f  %+.4f %%  sizes differ by at most %.3f  closed %s"
              % (part, a.volume, b.volume, dv * 100, ds, a.is_watertight))
        if not ok:
            fault("%s does not match %s" % (part, rel))


if __name__ == "__main__":
    main()
