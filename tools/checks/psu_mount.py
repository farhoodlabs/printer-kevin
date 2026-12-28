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
from endcap import box, cyl_x, cyl_y
from psu_nuts import check as check_nuts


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
names = ['bracket-front', 'bracket-rear', 'front-cap', 'rear-panel',
         'front-cap-camera', 'cap-camera-arm']
parts = {n: solid(trimesh.load(d / f'assembled-{n}.stl')) for n in names}
BF, BR, CAP, REAR, CAMERA_CAP, ARM = parts.values()
PSU = solid(trimesh.load(d / 'ref-psu.stl'))
I = solid(trimesh.load(d / 'ref-idler.stl'))
F = r['FACE']
ext=box(-30,-170,0,0,100,60); cage=box(-50,-216,0,0,-130,80); pulley=box(-54,-199,51,-35,-185,66)
# Retain the earlier low envelope for the parts test and report its conflict
# with the hardware separately. Its 49.4 mm lower bound is unverified.
belt=box(-45.7,-192,49.4,-36.7,116,52.8)+box(-45.7,-192,63.9,-36.7,116,65.3)
if args.y_belt:
    # Align the extrusion's right face and underside with the bracket frame.
    modeled_belt = solid(trimesh.load(args.y_belt)).translate([.032136873, 0, .048833795])
    bounds = modeled_belt.bounding_box()
    check('Expected the 9 mm Y belt in assembly coordinates',
          np.allclose([bounds[0], bounds[3]], [-45.7, -36.7], atol=.01)
          and bounds[1] < -120 and bounds[4] > 75 and 45 < bounds[2] < 55)
else:
    print('SKIP exact Y belt clearance (no --y-belt). Using Z51.75 lower bound from CAD.')
    modeled_belt = box(-45.7, -192, 51.75, -36.7, 116, 65.25)
clamp=box(-61.5,-150,54.7,-30,93,84); plate=box(-57,-150,67,25.2,93,84)
bedfwd=box(-106.5,-290,92.8,77.5,143,300)        # the bed at its most forward with a print of any height on it

lane = box(-67.2, -141, 33.01, -52.2, 129, 300)
frame = [ext, I, cage, pulley, belt, clamp, plate, bedfwd, lane]
for name, body in [*parts.items(), ('supply', PSU)]:
    clear(name+' vs frame, idler, belt, carriage, bed, sensor lane', body, *frame)
for pair in itertools.combinations([*parts.items(), ('supply', PSU)], 2):
    (n, a), (m, b) = pair
    if (n, m) != ('front-cap', 'front-cap-camera'):
        clear(n+' vs '+m, a, b)
print('Printed parts and PSU clear the frame, belt, carriage, bed, idler and sensor lane envelopes.')
print('Y drag chain travel and lid access are separate. See y_chain.py and issues #65 and #66.')
print('No overlap between assembled parts (two alternative caps).')
check('PSU placement', np.allclose(PSU.bounding_box(), [-108, -129, 2.1, -77, 91, 64.1]))
for cap in (CAP, CAMERA_CAP):
    bounds = np.array(cap.bounding_box())
    check('cap position', np.allclose(bounds, [-124.4, 68, 0, -67.2, 128.024093, 66.5]))
    check('idler alignment', np.allclose(bounds[[2, 4, 5]], np.array(I.bounding_box())[[2, 4, 5]], atol=.001))
    check('idler gap', np.isclose(I.bounding_box()[0]-bounds[3], 15))
    # The lower idler bevel rises to Z3.62 at Y105. Stay on the flat.
    filled('continuous side', box(-124.39, 75.01, 4, -120.61, 104.99, 64.4), cap)
    filled('closed return', box(-117, 68.1, 4, -109.2, 72.9, 62), cap)
    filled('inner return ramp', box(-120.5, 75, 6.1, -116.5, 80, 60.4), cap)
    # The exterior bevel and the ramp are parallel. Gauge nearly the full
    # diagonal thickness across the 7 × 7 bevel between the edge bands.
    gauge = box(.01, .005, 6.01, 7*np.sqrt(2)-.01, 9.385, 60.49)
    filled('9.38 mm through the bevel', gauge.rotate((0, 0, -45)).translate((-124.4, 75, 0)), cap)
    clear('pocket beyond ramp', cap, box(-120.5, 84.6, 6.1, -109.2, 104.9, 60.4))
    # Full relative travel of the supply envelope as the cover moves forward.
    swept = box(-108, -209, 2.1, -77, 91, 64.1)
    clear('PSU during withdrawal', cap, swept)
    check('flange relief', cap.min_gap(swept, 1) >= .33)
    for dy in range(81):
        clear('nose withdrawal', cap.translate([0, dy, 0]), BF, I)
print('Supply X=-108..-77 Y=-129..91 Z=2.1..64.1. Both caps level with idler, gap 15 mm.')

for name, bracket, y, mount, end, sign in [('front', BF, 69.5, 88, 91, 1), ('rear', BR, -114.5, -126, -129, -1)]:
    # Sample the centre and both feet of the diagonal on the print-bed end.
    outer = 55 if sign == 1 else -104
    for x in [-68, -54, -40]:
        z = 6.1 + (x+72)*19.2/36
        y0, y1 = sorted([outer+sign*.02, outer+sign*3.98])
        filled(name+' diagonal', box(x-.12, y0, z-2.1, x+.12, y1, z+2.1), bracket)
    for z in (15, 45):
        head = cyl_x(y, z, -42, -36, 5)
        shank = cyl_x(y, z, -37, -29, 3)
        clear(name+' M6 shank/head/key', bracket, shank, head, cyl_x(y, z, -130, -42, 3))
        clear(name+' M6 against modeled Y belt', modeled_belt, head, shank)
        gap = modeled_belt.min_gap(head, 100)
        check(name+' M6 touches modeled Y belt', gap > 0)
        print(f'{name} M6 at Z{z}: model gap {gap:.3f} mm')
        overlap = abs((head ^ belt).volume())
        if overlap > .001:
            print(f'HOLD #26: {name} head overlaps legacy Z49.4 envelope by {overlap:.2f} mm³. '
                  'Installed clearance unverified.')
    for z in (18.1, 48.1):
        a, b = sorted((end-sign*9.9, end))
        clear(name+' M3 pilot', bracket, cyl_y(-74.5, z, a, b, 1.38))
print('Both 4 x 4 diagonals present. Four M6 paths and end pilots clear.')
check_nuts(d)

for cap in (CAP, CAMERA_CAP):
    for z in (18.1, 48.1):
        clear('cap M3x18 head, shank and driver', cap, cyl_y(-74.5, z, 91, 100.2, 1.5),
              cyl_y(-74.5, z, 100.2, 103.2, 2.75), cyl_y(-74.5, z, 103.2, 210, 1.5))
    # The supply envelope is solid. Use the actual STEP screw centres for tools.
    opened = cap.translate([0, 25, 0])
    for z in (19.147, 27.647, 38.547, 47.047):
        driver = cyl_x(85.25, z, -200, -90, 4)
        clear('terminal access at +25', driver, opened, BF)
        check('terminal tool margin', driver.min_gap(opened, 5) >= 3.74)
        check('terminal covered when closed', (driver ^ cap).volume() > 90)
print('One-piece caps. 9.38 mm bevel gauge, M3x18 seats, 80 mm withdrawal and Ø8 tools at +25 mm checked.')

# #25. Allow for both 24 V pairs at the exit if they split at the PSU.
# These short straight gauges stop before the turn down alongside the idler.
for y in (97.5, 102.5):
    for z in (4.7, 9.3):
        clear('DC exit', cyl_x(y, z, -99, -60, 2.25), BF, PSU, I)
        span = Manifold.batch_hull([cyl_x(y+off, z, -99, -60, 2.25) for off in (-80, 0)])
        clear('lead withdrawal', span, CAP, CAMERA_CAP)
print('Both cap exits clear two 24 V pairs at Ø4.5 mm per lead. Terminations and bends unverified.')

xm = r['xm']
for z in r['ARM_SCREW_Z']:
    clear('arm mount', ARM, cyl_y(xm, z, F, F+4, 1.5), cyl_y(xm, z, F+4, F+7, 2.75),
          cyl_y(xm, z, F+7, F+127, 1.5))
    clear('arm pilot', CAMERA_CAP, cyl_y(xm, z, F-12, F, 1.38))
    wall = cyl_y(xm, z, F-12, F, 4.4) - cyl_y(xm, z, F-12, F, 1.41)
    filled('camera boss', wall, CAMERA_CAP)
for dy in (1, 10, 40):
    clear('arm removal', ARM.translate([0, dy, 0]), CAMERA_CAP)
print('Camera cap only: two M3x16 seats, 12 mm pilot engagement, 3 mm surrounding walls and arm removal checked.')

hy, hz = r['HINGE']
adp = trimesh.load(REPO/'parts/c920-webcam-adapter/c920-gopro-adapter.stl')
adp.apply_translation([0, 0, -23.1])
def placed(mesh,ang):
    q=mesh.copy(); q.apply_transform(trimesh.transformations.rotation_matrix(np.pi+np.radians(ang),[1,0,0])); q.apply_translation([xm,hy,hz]); return q
cam=trimesh.util.concatenate([trimesh.creation.box(bounds=[[-20,-15,-33.1],[20,15,-23.1]]),trimesh.creation.box(bounds=[[-47,-12,-62.1],[47,12,-33.1]])])

for angle in (-60, -45, -30, -15, 0, 15, 30, 45):
    adapter, camera = [solid(placed(t, angle)) for t in (adp, cam)]
    clear('C920 mount', ARM, adapter, camera)
    clear('camera', camera, CAMERA_CAP, I)
    overlap = (camera ^ bedfwd).volume()
    print(f'C920 at {angle:+3d}° vs bed and print: {overlap:.3f} mm³')
    if angle <= 30:
        check('C920 tilt', abs(overlap) < .001)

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
    if name == 'rear-panel':
        check(name+' flat panel face', np.allclose([p.extents[2], contact], [2.7, 4160.], atol=.1))
    if name in ('front-cap', 'front-cap-camera'):
        check(name+' flat front on bed', contact > 1600 and abs(p.extents[2]-(F-68)) < .001)
        if name == 'front-cap':
            floor = (down < -.999) & (abs(p.triangles_center[:, 2]-.8) < .001)
            area = p.area_faces[floor].sum()
            if r['ENGRAVING']:
                footprint = p.triangles[floor].reshape(-1, 3)
                check('Farhood Labs F mark floor', abs(area-636.865) < .05)
                check('F mark size', np.allclose(np.ptp(footprint, axis=0), [30.4, 30.4, 0], atol=.001))
                filled('wall behind engraving', box(-113.8, F-3.19, 20.7, -83.42, F-.801, 51.1), CAP)
                print(f'Farhood Labs mark: floor {area:.1f} mm² at 0.8 mm, 2.4 mm backing, one solid.')
            else:
                check('expected a plain standard face', area < .001)
print('PSU geometry checks complete. PRINT HOLD applies to every part.')
