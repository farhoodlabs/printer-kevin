"""Check rebuilt UHP-350 parts, in assembled and print coordinates.
Usage: python tools/checks/psu_mount.py OUT/psu-mount-build [--y-belt assembly-belt.stl]
Run on a trusted build directory. Frame envelopes are from docs/frame-geometry.md.
The belt and accelerometer lead are separate from the Y carrier. Check that in y_chain.py.
"""
import argparse
import itertools
import pickle
import sys
from pathlib import Path

import numpy as np
import trimesh
from manifold3d import Manifold, Mesh

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / 'parts/psu-mount'))
from brackets import CAD_TO_FRAME_X
from endcap import box, cyl_x
from psu_nuts import check as check_nuts
import travel


def solid(t):
    if not t.is_volume:
        raise ValueError('Expected a closed mesh')
    m = Manifold(Mesh(vert_properties=np.asarray(t.vertices, np.float32),
                      tri_verts=np.asarray(t.faces, np.uint32)))
    if m.is_empty():
        raise ValueError(f'Mesh conversion failed: {m.status()}')
    return m


def check(label, condition):
    if not condition:
        raise ValueError(label)


def clear(label, a, *others):
    volumes = [abs((a ^ b).volume()) for b in others]
    check(f'{label}: overlaps in mm³ {volumes}', max(volumes) < .001)


def filled(label, probe, body):
    check(f'{label}: missing material', abs((probe-body).volume()) < .001)


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('build', type=Path)
parser.add_argument('--y-belt', type=Path, help='SolidCraft world-space STL of Belt 650mm 9mm')
args = parser.parse_args()
d = args.build
with (d / 'ref.pkl').open('rb') as f:
    r = pickle.load(f)
names = ['bracket-front', 'bracket-rear', 'front-cap', 'rear-cap']
parts = {n: solid(trimesh.load(d / f'assembled-{n}.stl')) for n in names}
BF, BR, CAP, REAR = parts.values()
PSU = solid(trimesh.load(d / 'ref-psu.stl'))
I = solid(trimesh.load(d / 'ref-idler.stl'))
F = r['FACE']
ext=box(-30,-170,0,0,100,60); cage=box(-50,-216,0,0,-130,80); pulley=box(-54,-199,51,-35,-185,66)
# Z50 comes from the owner. The X span and other limits are model assumptions.
# This combination is a screen for the arm shape, not a measured belt path.
lower_edge = 50.
belt = (box(-45.7, -192, lower_edge, -36.7, 116, 52.8)
        + box(-45.7, -192, 63.9, -36.7, 116, 65.3))
print(f'Y belt lower edge Z{lower_edge:g} from 3060 underside. Assumed X -45.7 to -36.7 mm.')
print('Frame hardware M5. Screw head geometry and installed running gaps are not modeled.')
modeled_belt = None
if args.y_belt:
    # Align the extrusion's right face and underside with the bracket frame.
    modeled_belt = solid(trimesh.load(args.y_belt)).translate([.032136873, 0, .048833795])
    bounds = modeled_belt.bounding_box()
    check('Expected the 9 mm Y belt in assembly coordinates',
          np.allclose([bounds[0], bounds[3]], [-45.7, -36.7], atol=.01)
          and bounds[1] < -120 and bounds[4] > 75 and 45 < bounds[2] < 55)
else:
    print('SKIP optional SolidCraft belt comparison. Checking the reported belt height.')
motion = travel.swept()
lane = box(-67.2, -141, 33.01, -52.2, 129, 300)
frame = [ext, I, cage, pulley, belt, lane, *(m for _, _, m in motion)]
for name, body in [*parts.items(), ('supply', PSU)]:
    clear(name+' vs frame, idler, belt, carriage, bed, sensor lane', body, *frame)
for pair in itertools.combinations([*parts.items(), ('supply', PSU)], 2):
    (n, a), (m, b) = pair
    clear(n+' vs '+m, a, b)
print('Printed parts and PSU clear the frame, belt, carriage, bed, idler and sensor lane envelopes.')
print('Y drag chain travel and lid access are separate. See y_chain.py and issues #65 and #66.')
print('No overlap between assembled parts.')
check('PSU placement', np.allclose(PSU.bounding_box(), [-111, -129, 2.1, -80, 91, 64.1]))
bounds = np.array(CAP.bounding_box())
check('cap position', np.allclose(bounds, [-127.4, 68, 0, -70.2, 128.024093, 66.5]))
check('idler alignment', np.allclose(bounds[[2, 4, 5]], np.array(I.bounding_box())[[2, 4, 5]], atol=.001))
check('idler gap', np.isclose(I.bounding_box()[0]-bounds[3], 18))
check('50 mm clear span', np.isclose(ext.bounding_box()[0]-PSU.bounding_box()[3], 50))
for name, arm in [('front', BF), ('rear', BR)]:
    check(name+' span', np.allclose(np.array(arm.bounding_box())[[0, 3]], [-80, -30], atol=.001))
    print(f'{name} plastic to assumed belt envelope {belt.min_gap(arm, 20):.3f} mm (reference only)')
    # The printed arms (1ac7e01) ended at X -36 at belt height. Guard against
    # new plastic projecting beyond that face, independently of head type.
    clear(name+' upper pad beyond printed face', arm,
          box(-48, -155, lower_edge, -36, 100, 65.3))
    if modeled_belt is not None:
        cad_gap = modeled_belt.min_gap(arm, 20)
        print(f'{name} plastic to CAD belt {cad_gap:.3f} mm')
        check(name+' plastic touches CAD belt', cad_gap > 1e-6)
# In each trial the 50 mm span includes both interface layers. The boxes
# reserve space only. They do not qualify a particular sink or heat load.
for height, bottom in ((20, 5), (30, .5)):
    trial = box(-80, -69, bottom, -30, 31, bottom+height)
    clear('heat sink envelope', trial, *parts.values(), lane, belt, *(m for _, _, m in motion))
    if modeled_belt is not None:
        clear('heat sink vs CAD belt', trial, modeled_belt)
    print(f'100 x 50 x {height} mm envelope at Z{bottom:g}. Belt {trial.min_gap(belt, 50):.2f} mm, '
          f'motion {min(trial.min_gap(m, 50) for _, _, m in motion):.2f} mm, '
          f'sensor lane {trial.min_gap(lane, 50):.2f} mm.')
# Retain the part-local wall probes independently of the installation.
local_cap = CAP.translate([-CAD_TO_FRAME_X, 0, 0])
# The lower idler bevel rises to Z3.62 at Y105. Stay on the flat.
filled('continuous side', box(-124.39, 75.01, 4, -120.61, 104.99, 64.4), local_cap)
filled('closed return', box(-117, 68.1, 4, -109.2, 72.9, 62), local_cap)
filled('inner return ramp', box(-120.5, 75, 6.1, -116.5, 80, 60.4), local_cap)
# The exterior bevel and the ramp are parallel. Gauge nearly the full
# diagonal thickness across the 7 × 7 bevel between the edge bands.
gauge = box(.01, .005, 6.01, 7*np.sqrt(2)-.01, 9.385, 60.49)
filled('9.38 mm through the bevel', gauge.rotate((0, 0, -45)).translate((-124.4, 75, 0)), local_cap)
clear('pocket beyond ramp', local_cap, box(-120.5, 84.6, 6.1, -109.2, 104.9, 60.4))
# Full relative travel of the supply envelope as the cover moves forward.
swept = box(-111, -209, 2.1, -80, 91, 64.1)
clear('PSU during withdrawal', CAP, swept)
check('flange relief', CAP.min_gap(swept, 1) >= .33)
for dy in range(81):
    clear('nose withdrawal', CAP.translate([0, dy, 0]), BF, I)
print('Supply X=-111..-80 Y=-129..91 Z=2.1..64.1. Cap level with idler, gap 18 mm.')

for name, bracket, y, mount, end, sign in [('front', BF, 69.5, 88, 91, 1), ('rear', BR, -114.5, -126, -129, -1)]:
    # Sample the centre and both feet of the diagonal on the print-bed end.
    outer = 55 if sign == 1 else -104
    for x in [-68, -54, -40]:
        z = 6.1 + (x-CAD_TO_FRAME_X+72)*19.2/36
        y0, y1 = sorted([outer+sign*.02, outer+sign*3.98])
        filled(name+' diagonal', box(x-.12, y0, z-2.1, x+.12, y1, z+2.1), bracket)
    for z in (15, 45):
        # The owner's M5 bolts use the same frame holes as the printed pair.
        # Verify the shank, bore, grip and driver path independently of head style.
        shank = cyl_x(y, z, -36, -29, 2.5)
        bore = cyl_x(y, z, -37, -29, 3.19)
        seat = cyl_x(y, z, -36, -30, 4.2) - cyl_x(y, z, -36, -30, 3.21)
        clear(name+' M5 shank, bore and tool', bracket, shank, bore, cyl_x(y, z, -130, -36, 3))
        filled(name+' 6 mm grip around frame bore', seat, bracket)
        clear(name+' M5 shank vs belt envelope', shank, belt)
        if modeled_belt is not None:
            clear(name+' M5 shank vs CAD belt', shank, modeled_belt)
        print(f'{name} M5 at Y{y:g} Z{z} has a clear bore, 6 mm grip and tool path.')
print('Both 4 × 4 diagonals present. Neither upper pad extends beyond the printed face at Z50.')
check_nuts(d)
check('rear cap position', np.allclose(REAR.bounding_box(), [-127.4,-181,-1,-70.2,-106,67.2]))
clear('rear withdrawal past supply', REAR, box(-111,-129,2.1,-80,171,64.1))
for dy in range(1, 81):
    clear('rear withdrawal', REAR.translate([0,-dy,0]), BR, cage, pulley)
# The supply envelope is solid. Use the actual STEP screw centres for tools.
opened = CAP.translate([0, 25, 0])
for z in (19.147, 27.647, 38.547, 47.047):
    driver = cyl_x(85.25, z, -200, -93, 4)
    clear('terminal access at +25', driver, opened, BF)
    check('terminal tool margin', driver.min_gap(opened, 5) >= 3.74)
    check('terminal covered when closed', (driver ^ CAP).volume() > 90)
print('One-piece cap. 9.38 mm bevel gauge, Ø5.5 head paths, seats, 80 mm withdrawal and Ø8 tools at +25 mm checked.')
print('HOLD #57. Hardware fit and repeated removal require physical checks.')

# #25. Allow for both 24 V pairs at the exit if they split at the PSU.
# These short straight gauges stop before the turn down alongside the idler.
for y in (97.5, 102.5):
    for z in (4.7, 9.3):
        clear('DC exit', cyl_x(y, z, -102, -60, 2.25), BF, PSU, I)
        span = Manifold.batch_hull([cyl_x(y+off, z, -102, -60, 2.25) for off in (-80, 0)])
        clear('lead withdrawal', span, CAP)
print('Cap exit clears two 24 V pairs at Ø4.5 mm per lead. Terminations and bends unverified.')

parts['iec-panel'] = solid(trimesh.load(d / 'assembled-iec-panel.stl'))
parts['nut-sample'] = solid(trimesh.load(d / 'assembled-nut-sample.stl'))
for name, body in parts.items():
    p = trimesh.load(d / f'kevin-psu-{name}.stl')
    check(name+' print mesh', p.is_volume and p.body_count == 1 and abs(p.bounds[0, 2]) < .001)
    check(name+' print volume', np.isclose(p.volume, body.volume(), rtol=1e-5))
    down = p.face_normals[:, 2]
    bed = p.triangles[:, :, 2].max(axis=1) < .001
    contact = p.area_faces[bed & (down < -.999)].sum()
    shallow = p.area_faces[~bed & (down < -np.sqrt(.5)-1e-4)].sum()
    print(f'{name:19s} bed contact {contact:6.1f} mm², downward faces below 45° off bed {shallow:6.1f} mm²')
    if name == 'rear-cap':
        check('rear cap bed face', contact > 1000 and abs(p.extents[2]-75.0)<.001)
        side = (p.face_normals[:, 0] < -.999) & (abs(p.triangles_center[:, 0]-.8)<.001)
        side_area = p.area_faces[side].sum()
        check('rear side mark', abs(side_area - (636.865 if r['ENGRAVING'] else 0)) < .05)
        filled('rear mark wall', box(-126.59,-159,17.9,-123.61,-128.6,48.3), REAR)
        print(f'Rear side recess floor {side_area:.2f} mm². At least 3 mm nominal backing.')
    if name == 'front-cap':
        check(name+' flat front on bed', contact > 1600 and abs(p.extents[2]-(F-68)) < .001)
        floor = (down < -.999) & (abs(p.triangles_center[:, 2]-.8) < .001)
        area = p.area_faces[floor].sum()
        if r['ENGRAVING']:
            footprint = p.triangles[floor].reshape(-1, 3)
            check('Farhood Labs F mark floor', abs(area-636.865) < .05)
            check('F mark size', np.allclose(np.ptp(footprint, axis=0), [30.4, 30.4, 0], atol=.001))
            filled('wall behind engraving', box(-113.8, F-3.19, 20.7, -83.42, F-.801, 51.1), local_cap)
            print(f'Farhood Labs mark: floor {area:.1f} mm² at 0.8 mm, 2.4 mm backing, one solid.')
        else:
            check('expected a plain standard face', area < .001)
print('PSU geometry checks complete. PRINT HOLD applies to every part.')
