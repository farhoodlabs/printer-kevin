"""Kevin EVA 3 FBS Cartesian carriage for a 9 mm GT2 belt.

python build.py OUT
The Squirrelbrain FBS 1.1 plate and panels are taken from the mounted machine
(Printables 310673, EVA mod 301153). Preserve both air interfaces and the
chain mount. Export the native plate and right cover. Preserve the original left cover.
Mesh derivatives CC BY-NC-SA 4.0. See README for attribution.
"""
import argparse
import json
import shutil
import subprocess
from pathlib import Path
import numpy as np
import trimesh
from manifold3d import CrossSection, Manifold, Mesh
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from print_hold import export_held


REFERENCE = Path(__file__).with_name('reference')
# Centre of the FBS front face on the bottom edge in the machine STEP.
ORIGIN = np.array([69.75080174, -73.62858896, 185.19731545])
WIDTH = 9.0
# The wider belt grows toward -Y. The idler-side datum stays fixed.
# The grabber has a 9.1 mm wide blind groove. Centre it on the belt
# at Y=-6.2, accounting for the 0.45 offset to the screw centre.
AXIS_Y = -2.15 - WIDTH/2
AXIS_Z = 44.85
WEB = -(WIDTH+4.6)
BOTTOM, TOP = 20.4, 49.85
GAP = .30


def read(path, origin=ORIGIN):
    t = trimesh.load(path)
    vertices = t.vertices-origin
    # Remove STL coordinate noise on the machined datums before the cuts.
    rounded = np.round(vertices, 2)
    v = np.where(abs(vertices-rounded) < .00002, rounded, vertices)
    m = Manifold(Mesh(vert_properties=v.astype(np.float32), tri_verts=t.faces.astype(np.uint32)))
    if m.is_empty() or not t.is_volume:
        raise ValueError(f'Invalid input mesh {path}')
    return m


def box(x, y, z, X, Y, Z):
    return Manifold.cube([X-x, Y-y, Z-z]).translate([x, y, z])


def through_x(x, end, r):
    return Manifold.cylinder(end-x, r, r, 64).rotate([0, 90, 0]).translate([x, AXIS_Y, AXIS_Z])


def through_y(xz, back, front):
    return Manifold.extrude(CrossSection.even_odd([np.array(xz)]), front-back).rotate([90, 0, 0]).translate([0, front, 0])


def arc(x, z, radius, start, end, points=17):
    a = np.radians(np.linspace(start, end, points))
    return list(zip(x+radius*np.cos(a), z+radius*np.sin(a)))


def mesh(m):
    g = m.to_mesh()
    t = trimesh.Trimesh(g.vert_properties[:, :3], g.tri_verts)
    if not t.is_volume or t.body_count != 1:
        raise ValueError(f'Expected a single closed part ({m.status()}, {t.body_count} bodies)')
    return t


def export_cad(out, name, rotation, offset):
    """Keep the SolidCraft print face and check it against the assembly datum."""
    body = f'kevin-fbs-{name}'
    target = out / f'kevin-fbs-9mm-{name}.stl'
    source = Path(__file__).resolve().with_name(target.with_suffix('.sc').name)
    local = out / f'assembled-{name}.stl'
    settings = dict(bodies=[body], chord=.002, flat_faces='compact', curved_faces='chord')
    commands = [
        dict(command='body.print_faces', params=dict(bodies=[body])),
        dict(command='file.export', params=dict(settings, path=str(target), lay_on_print_faces=True)),
        dict(command='file.export', params=dict(settings, path=str(local))),
    ]
    cli = shutil.which('solidcraft-cli') or '/Applications/SolidCraft.app/Contents/MacOS/solidcraft-cli'
    report = out / f'{name}-export.json'
    subprocess.run([cli, 'run', '-', '--in', str(source), '--quiet', '--param-check', 'strict',
                    '--results', '--json-out', str(report)], input=json.dumps(commands), text=True, check=True)
    faces, plate, world = json.loads(report.read_text())
    if not faces['all_set'] or plate.get('print_faces') != [body] or plate.get('warnings') or world.get('warnings'):
        raise ValueError(f'Inspect SolidCraft export in {report}')
    flat, model = (trimesh.load(f, process=False) for f in (target, local))
    flat.apply_translation(-flat.bounds[0])
    if not np.allclose(flat.triangles, model.triangles, atol=.00005, rtol=0):
        raise ValueError(f'{name} print face no longer matches the local datum')
    model.vertices = model.vertices @ np.transpose(rotation) + ORIGIN + offset
    for obj, path in [(flat, target), (model, local)]:
        obj.merge_vertices()
        if not obj.is_volume or obj.body_count != 1:
            raise ValueError(f'{name} must be one closed body')
        export_held(obj, path)


def build(out):
    out = out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    export_cad(out, 'backplate', [[1, 0, 0], [0, 0, -1], [0, 1, 0]], [-22, 0, 0])
    export_cad(out, 'panel-right', [[0, 0, -1], [-1, 0, 0], [0, 1, 0]], [22, -3.5, 19.4])
    # The left panel remains the original mesh derivative.
    left = read(REFERENCE/'left.stl') - box(-24, WEB-GAP, BOTTOM-GAP, 24, 1, TOP+GAP)
    t = mesh(left)
    export_held(t.copy().apply_translation(ORIGIN), out/'assembled-panel-left.stl')
    q = trimesh.Trimesh(t.vertices[:, [1, 2, 0]], t.faces)
    export_held(q.apply_translation(-q.bounds[0]), out/'kevin-fbs-9mm-panel-left.stl')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out', type=Path)
    build(parser.parse_args().out)
