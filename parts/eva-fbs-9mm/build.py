"""Kevin EVA 3 FBS Cartesian carriage for a 9 mm GT2 belt.

python build.py OUT
The Squirrelbrain FBS 1.1 plate and panels are taken from the mounted machine
(Printables 310673, EVA mod 301153). Preserve both air interfaces and the
chain mount. Rebuild the belt section and both removable wiring covers.
Mesh derivatives CC BY-NC-SA 4.0. See README for attribution.
"""
import argparse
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
PITCH = 2.0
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


def belt_end():
    # One end folds down the left wall, around a 1.5 mm radius and
    # back into the rack. The other end lives in the sliding 9 mm grabber.
    p = [(-23, 39.55)]
    p += arc(-18.7, 38.55, 1, 90, 0)
    p += arc(-14.5, 35.4, 3.2, 180, 270)
    for k in range(13):
        x = -14.5 + k*PITCH
        p += [(x, 32.95), (x+1, 32.95), (x+1, 32.2)]
        if k != 12:
            p.append((x+PITCH, 32.2))
    p += [(12, 32.2), (12, 33.9)]
    p += arc(-14.5, 35.4, 1.5, 270, 180)
    p += arc(-17.7, 39.55, 1.7, 0, 90)
    p += [(-23, 41.25)]
    return through_y(p, -WIDTH-2.2, 1)


def backplate():
    stock = read(REFERENCE/'plate.stl')
    # Keep the FBS spine behind the belt. The entire new band is 44 wide,
    # with backing at both ends so the widened pockets have a floor.
    body = stock - box(-23, WEB, BOTTOM, 23, 1, TOP)
    plan = [(-22, WEB), (22, WEB), (22, -.2), (21.8, 0), (-21.8, 0), (-22, -.2)]
    band = Manifold.extrude(CrossSection.even_odd([np.array(plan)]), TOP-BOTTOM)
    body += band.translate([0, 0, BOTTOM])
    # Flare the return passage at the ends, preserving the 0.6 mm front skin.
    lower = [(-23, 21.6), (-20, 24.6), (20, 24.6), (23, 21.6),
             (23, 32.6), (20, 29.6), (-20, 29.6), (-23, 32.6)]
    body -= through_y(lower, -WIDTH-2.6, -.6)
    body -= belt_end()
    body -= box(-14, AXIS_Y-5.25, 35.9, 23, AXIS_Y+5.25, 49.5)
    # M3 x 40 socket screw, captive square nut in the sliding grabber.
    body -= through_x(-23, -18, 3.0) + through_x(-19, -13, 1.7)
    return body


def side(name):
    # Keep the existing screw tab and wire clips. Recess the forward edge
    # around the thicker band and clear the moving belt and grabber.
    return read(REFERENCE/f'{name}.stl') - box(-24, WEB-GAP, BOTTOM-GAP, 24, 1, TOP+GAP)


def mesh(m):
    g = m.to_mesh()
    t = trimesh.Trimesh(g.vert_properties[:, :3], g.tri_verts)
    if not t.is_volume or t.body_count != 1:
        raise ValueError(f'Expected a single closed part ({m.status()}, {t.body_count} bodies)')
    return t


def build(out):
    out.mkdir(parents=True, exist_ok=True)
    for name, body, turn in [
        ('backplate', backplate(), [[1, 0, 0], [0, 0, 1], [0, -1, 0]]),
        ('panel-left', side('left'), [[0, 1, 0], [0, 0, 1], [1, 0, 0]]),
        ('panel-right', side('right'), [[0, -1, 0], [0, 0, 1], [-1, 0, 0]]),
    ]:
        t = mesh(body)
        export_held(t.copy().apply_translation(ORIGIN), out/f'assembled-{name}.stl')
        q = trimesh.Trimesh(t.vertices @ np.transpose(turn), t.faces)
        q.apply_translation(-q.bounds[0])
        if not q.is_volume or not np.isclose(t.volume, q.volume):
            raise ValueError(name)
        export_held(q, out/f'kevin-fbs-9mm-{name}.stl')
        print(name, 'print size', q.extents.round(2), 'volume', round(q.volume, 1))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out', type=Path)
    build(parser.parse_args().out)
