"""Fit Aldoale's separate Printables 298752 files to the rebuilt rear mount.
Usage: psu_back_cover.py BUILD BACK.stl [ORIGINAL_DOOR.stl] [--iec IEC.stl]
The new plain rear panel is always tested. The original door is an alternate.
"""
import argparse
import pickle
import numpy as np
import trimesh
from manifold3d import Manifold, Mesh
from pathlib import Path
from psu_nuts import check_cover

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('build', type=Path)
parser.add_argument('cover')
parser.add_argument('door', nargs='?')
parser.add_argument('--iec')
args = parser.parse_args()
with (args.build/'ref.pkl').open('rb') as f:
    r = pickle.load(f)


def load(path, original=False):
    m = trimesh.load(path)
    if original:
        # The source puts the rear end of the supply at z=-184. The
        # exploded cover, door and IEC support are another 43.8 mm back.
        x, y, z = m.vertices.T
        m.vertices = np.c_[r['XP']+16.5-y, r['YS0']+184+43.8+z, r['ZP'][0]+30.75-x]
    body = Manifold(Mesh(vert_properties=np.asarray(m.vertices, np.float32),
                         tri_verts=np.asarray(m.faces, np.uint32)))
    if not m.is_volume or body.is_empty():
        raise ValueError(f'Expected a closed solid: {path}')
    return body


def box(x, y, z, X, Y, Z):
    return Manifold.cube([X-x, Y-y, Z-z]).translate([x, y, z])


def clear(name, a, b):
    v = abs((a ^ b).volume())
    if v > .001:
        raise ValueError(f'{name}: {v:.3f} mm³ interference')


cover = load(args.cover, True)
panel = load(args.build/'assembled-rear-panel.stl')
bracket = load(args.build/'assembled-bracket-rear.stl')
check_cover('Rear cover', cover, bracket, -126, -1)
supply = load(args.build/'ref-psu.stl')
frame = [box(-50,-216,0,0,-130,80), box(-54,-199,51,-35,-185,66),
         box(-30,-170,0,0,100,60), box(-32,-212,33,10,-170,79), box(-54,-193,57,8,-176,60)]
parts = {'back cover': cover, 'plain rear panel': panel}
if args.iec:
    parts['IEC support'] = load(args.iec, True)
if args.door:
    parts['original door'] = load(args.door, True)

for name, body in parts.items():
    print(name, 'bounds', np.round(body.bounding_box(), 2).tolist())
    for other in [bracket, supply, *frame]:
        clear(name+' vs bracket, supply, cage, pulley, extrusion, motor or shaft', body, other)
    for key, other in parts.items():
        if name != key and {name, key} != {'plain rear panel', 'original door'}:
            clear(name+' vs '+key, body, other)

if not np.isclose(cover.bounding_box()[1], r['YS0']-70.6, atol=.01):
    raise ValueError('Check the input cover orientation and the exploded offset')
for dx in (1, 3, 10, 38):
    for other in [cover, bracket, supply] + ([parts['IEC support']] if args.iec else []):
        clear('panel removal', panel.translate([-dx, 0, 0]), other)
print('No assembly clashes. Plain panel pulls clear to 38 mm.')
for z in r['END_Z']:
    # The stock file has a 0.4 mm web between counterbore and through hole.
    # Require the *entire* intersection to lie there, on both screw axes.
    pin = Manifold.cylinder(60, 1.5, 1.5, 64).rotate([-90, 0, 0])
    pin = pin.translate([r['X_BOLT'], r['YS0']-60, z])
    web = pin ^ cover
    bounds = web.bounding_box()
    print(f'Ø3 probe at Z={z:.1f}, stock cover web {web.volume():.3f} mm³, Y={bounds[1]:.2f}..{bounds[4]:.2f}')
    if not np.allclose([bounds[1], bounds[4]], [r['YS0']-15, r['YS0']-14.6], atol=.001):
        raise ValueError('Unexpected rear fastener obstruction')
for k in (.2, .5, 1):
    x, y, z, X, Y, Z = supply.bounding_box()
    grown = box(x-k, y-k, z-k, X+k, Y, Z+k)
    plate = box(X-k, y-k, z-k, X+5+k, r['REAR'][0]+25, Z+k)
    print(f'Cover vs supply / plate grown {k:.1f} mm: {(cover ^ grown).volume():.2f} / {(cover ^ plate).volume():.2f} mm³')
print(f'Cover ends {cover.bounding_box()[1]+216:.1f} mm ahead of the rear of the Y motor cage.')
if not args.iec:
    print('IEC support not supplied, skipped.')
print('PRINT HOLD - geometry checks only. No part is cleared for printing.')
