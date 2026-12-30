"""Check the linked camera, fasteners and real housing meshes exported from Kevin.

Run with a folder of assembly-space STLs or use solidcraft_design.py --export.
All lengths are in mm. This check cannot establish the physical fit of a cable.
"""
from pathlib import Path
import sys

import numpy as np
import trimesh
from manifold3d import Manifold, Mesh

# Machine frame at the saved nozzle height. The reference point is the front of
# the nominal 5 mm protruding barrel. Camera X runs lengthwise toward the cable.
LENS = np.array([108., -102., 185.7])
YAW, TILT = np.radians([21., 12.])
U = np.array([np.sin(YAW), np.cos(YAW), 0.])
DEPTH = np.array([np.cos(YAW)*np.cos(TILT), -np.sin(YAW)*np.cos(TILT), np.sin(TILT)])
AXES = np.column_stack((U, np.cross(DEPTH, U), DEPTH))
ORIGIN = LENS - U*1.4 + DEPTH*5
SEAT = np.array([*ORIGIN[:2], 208.697316])
CAMERA_REFERENCES = ('ov5640-nut-lower', 'ov5640-nut-upper', 'ov5640-lens-gauge',
                     'Body1', 'Body2', 'Body3', 'Body4', 'Body5', 'Body6')


def mount_in_print_pose(mesh):
    """Motor face X137.7 down. Layer planes trace the open belt path."""
    mesh.vertices = mesh.vertices[:, [2, 1, 0]] * [1, 1, -1]
    mesh.apply_translation(-mesh.bounds[0])
    return mesh


def cover_in_print_pose(mesh):
    mesh.vertices = (mesh.vertices - ORIGIN) @ AXES + [42., 9.8, 0]
    return mesh


def back_in_print_pose(mesh):
    """Map the keyed back to its marked face using the same fixed datum as the front."""
    mesh = cover_in_print_pose(mesh)
    mesh.vertices = (mesh.vertices - [42., 9.8, 0]) * [1, -1, -1] + [39.15, 8, 14.2]
    if (not mesh.is_volume or mesh.body_count != 1 or
            not np.allclose(mesh.bounds, [[0, 0, 0], [78.3, 16, 9.2]], atol=.001)):
        raise ValueError('Unexpected OV5640 back size or placement')
    return mesh


def check_cover(mesh):
    """Verify the blind mark and the orientation of the asymmetric artwork."""
    if not np.allclose(mesh.bounds, [[0, 0, 0], [84., 19.6, 14.2]], atol=.001):
        raise ValueError('Unexpected cover size or position')
    floor = np.all(np.abs(mesh.triangles[:, :, 2] - .4) < .0001, axis=1)
    area = mesh.area_faces[floor].sum()
    points = mesh.triangles[floor].reshape(-1, 3)
    if (abs(area - 75.97644) > .002 or
            not np.allclose(points.min(0), [55.75, 4.55, .4], atol=.001) or
            not np.allclose(points.max(0), [66.25, 15.05, .4], atol=.001)):
        raise ValueError('Unexpected Farhood Labs mark size, location or depth')
    # The bevel must narrow continuously into the lens bore without a flat roof.
    for z, width in ((.1, 14.1), (.8, 12.7), (1.4, 11.5), (2.4, 10.75)):
        section = mesh.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
        holes = [v[:, :2] for v in section.discrete if v[:, 0].min() > 34 and v[:, 0].max() < 51]
        if len(holes) != 1 or not np.allclose(np.ptp(holes[0], axis=0), width, atol=.012):
            raise ValueError(f'Unexpected lens bevel at Z{z}')
        if not np.allclose((holes[0].max(0) + holes[0].min(0)) / 2, [43.4, 9.8], atol=.01):
            raise ValueError('Lens centre moved')
    print('  Octagonal seat tapers into the 10.75 mm lens bore.')
    # Top plane and two asymmetric corners of the >_ knockout in SVG coordinates.
    for u, v in [(72.1, 15), (41.5, 112.8), (146.5, 178)]:
        expected = [61.0 - (u-120)*.05, 9.8 - (v-120)*.05, .4]
        if np.linalg.norm(points - expected, axis=1).min() > .001:
            raise ValueError('Cover mark missing or inverted')
    print('  One upright 10.5 mm Farhood Labs mark below lens, 0.4 mm recessed.')


def box(a, b):
    return Manifold.cube(np.subtract(b, a)).translate(a)


def cylinder(x, y, z, height, radius, along_y=False):
    tool = Manifold.cylinder(height, radius, radius, 96)
    if along_y:
        tool = tool.rotate([-90, 0, 0])
    return tool.translate([x, y, z])


def clear(label, one, other):
    overlap = (one ^ other).volume()
    if not np.isfinite(overlap) or abs(overlap) > .001:
        raise ValueError(f'{label} overlap {overlap:.4f} mm³')


def check_housing(folder):
    """Use the installed bodies in lens coordinates. Positive X runs toward the cable exit."""
    def local(name):
        m = cover_in_print_pose(trimesh.load(folder / (name + '.stl')))
        vertices = np.array(m.vertices - [42., 9.8, 0], np.float32)
        return Manifold(Mesh(vertices, np.array(m.faces, np.uint32)))

    front, back = local('panzer-cover-x1'), local('ov5640-back')
    for z in np.arange(0, 8.1, .2):
        clear('Shell closure', front, back.translate([0, 0, z]))
    # Match the tray that closed with the module plugged in. A loose board
    # inside an empty cavity would also pass a collision-only check.
    board = box([-31.25, -4.5, 5.], [31.25, 4.5, 6.])
    clear('PCB register', back, box([-31.2, -4.59, 5.01], [31.2, 4.59, 5.99]))
    supported = (board.translate([0, 0, .1]) ^ back).volume() / .1
    if back.min_gap(board, 1.) > .002 or supported < 380:
        raise ValueError(f'Missing board seat, {supported:.1f} mm² bearing')
    for shift in (-.2, .2):
        if (board.translate([0, shift, 0]) ^ back).volume() < 3:
            raise ValueError('Missing PCB side register')
    clear('Plug recess', front, box([25.36, -4.59, 1.11], [35.34, 4.59, 4.99]))
    clear('Front bend relief', front, box([35.34, -4.2, 3.51], [37.65, 4.2, 4.04]))
    clear('Back bend relief', back, box([27, -4.2, 6.61], [33.54, 4.2, 6.99]))
    # A trial row of loose leads after the plug, turning around the PCB end.
    # This checks for obstructions. Actual insulation and bend radius can differ.
    # 1.5 mm centerline radius on the return. Follow the outlet inboard.
    path = [(32., 3.0)]
    path.extend((33.0 + 1.5*np.sin(t), 4.5 - 1.5*np.cos(t))
                for t in np.linspace(0, np.pi * .92, 18))
    path.extend([(32.35, 6.21), (31.7, 6.51), (31.02, 6.84),
                 (30., 7.45), (27., 9.7), (25., 12.), (25., 15.)])
    sections = [cylinder(x, -3., z, 6., .45, along_y=True) for x, z in path]
    for a, b in zip(sections, sections[1:]):
        sweep = (a + b).hull()
        for obstacle in (board, front, back):
            clear('Lead turn', sweep, obstacle)
    wire = box([22.31, -2, 6], [27.69, 10, 15])
    clear('Unplugged or attached wire side entry', back, wire)
    clear('Gate across the lay-in slot', front, box([22.6, -2, 6], [27.4, 4.5, 15]))
    if (box([22.6, 6.8, 6.61], [27.4, 7.9, 12.65]) - front).volume() > .001:
        raise ValueError('Missing wire gate')
    for part in (front, back):
        clear('Board gauge', part, board)
        clear('Cable outlet', part, box([20.7, -4.4, 5.2], [30.2, 4.4, 16]))
    for sign, nut_name, bolt_name in ((1, 'ov5640-nut-lower', 'Body3'),
                                      (-1, 'ov5640-nut-upper', 'Body4')):
        nut, bolt = local(nut_name), local(bolt_name)
        x = sign * 36.1
        expected = [x-.9, -2.75, 7, x+.9, 2.75, 12.5]
        if not np.allclose(nut.bounding_box(), expected, atol=.002, rtol=0):
            raise ValueError(f'Unexpected DIN 562 nut at {x}')
        clear('Nut against cover', nut, front)
        clear('Nut against back', nut, back)
        lo, hi = sorted([sign * 34.6, sign * 37])
        clear('6 x 2.4 mm slot and entry', back, box([lo, -3, 2], [hi, 3, 12.6]))
        stop = box([lo, -3, 12.61], [hi, 3, 14.19])
        if (stop - back).volume() > .001:
            raise ValueError(f'Missing square nut stop at {x}')
        if (nut.translate([0, 0, -.7]) ^ front).volume() < 1:
            raise ValueError(f'Cover fails to retain nut at {x}')
        turned = nut.translate([-x, 0, -9.75]).rotate([45, 0, 0]).translate([x, 0, 9.75])
        if (turned ^ back).volume() < .5:
            raise ValueError(f'Nut can spin at {x}')
        pad = Manifold.cylinder(.74, 3.25, 3.25, 96) - Manifold.cylinder(1., 2., 2., 96)
        pad = pad.rotate([0, sign*90, 0]).translate([sign*41.255, 0, 9.75])
        if (pad - front).volume() > .001:
            raise ValueError('Missing integral washer on the cover')
        tip = bolt.bounding_box()[0 if sign > 0 else 3]
        if abs(tip - sign * 34.0) > .002:
            raise ValueError('Expected M3x8 reaching 1.2 mm past nut')
        # A 3.38 mm plug must pass the horizontal bores and reach the blind end.
        gauge = Manifold.cylinder(9, 1.69, 1.69, 96).rotate([0, sign*90, 0])
        gauge = gauge.translate([sign * 32.91, 0, 9.75])
        for part in (front, back):
            clear('M3 clearance down to blind bottom', part, gauge)
        end = box([sign * 32.6 - .1, -1, 8.75], [sign * 32.6 + .1, 1, 10.75])
        if (end - back).volume() > .001:
            raise ValueError('Open tip pocket')
    # Attach the back to the carrier before installing the board and end screws.
    mount = local('x-camera-mount')
    for name, x in [('Body5', .6), ('Body6', 12.6)]:
        bolt = local(name)
        expected = [x-2.75, -2.75, 8.4, x+2.75, 2.75, 19.4]
        if not np.allclose(bolt.bounding_box(), expected, atol=.005, rtol=0):
            raise ValueError(f'Unexpected direct screw location at {x}: {bolt.bounding_box()}')
        clear('M3 head against board', board, bolt)
        clear('6.4 mm counterbore', back, cylinder(x, 0, 6., 5.399, 3.19))
        clear('Key and screw access', back, cylinder(x, 0, -8, 19.399, 3.0))
        clear('M3 through back', back, cylinder(x, 0, 11, 4, 1.69))
        bearing = cylinder(x, 0, 11.401, 2.798, 3.9) - cylinder(x, 0, 11, 4, 1.71)
        if (bearing - back).volume() > .001:
            raise ValueError('Interrupted 2.8 mm housing land')
        clear('4.2 mm insert pilot', mount, cylinder(x, 0, 14, 6.449, 2.09))
        wall = cylinder(x, 0, 14.55, 4.7, 3.85) - cylinder(x, 0, 14, 6, 2.11)
        floor = cylinder(x, 0, 20.46, 1, 2.1)
        if (wall - mount).volume() > .001 or (floor - mount).volume() > .001:
            raise ValueError('Insufficient insert boss or pilot floor')
    print('  Two internal M3x8, 2.8 mm bearing lands. 2.4 mm to bare board, 1.05 mm to pilot bottom.')
    print('  Verify 4.2 x 6.25 mm pilots against actual inserts and check rear PCB components.')
    print('  Two 6 x 2.4 mm DIN 562 pockets. Loading, stops, cover retention and anti-rotation checked.')
    print('  M3x8 tips 1.2 mm past the nuts, 1.1 mm to the blind ends before clamping.')
    print(f'  62.5 x 9 x 1 mm PCB gauge, {supported:.1f} mm² seat and two side registers.')
    print('  Plug recess, 6 x 0.9 mm trial wire turn, side entry and keyed closure clear.')


def check_installed(folder):
    def read(name):
        mesh = trimesh.load(folder / (name + '.stl'))
        if not mesh.is_volume or mesh.body_count != 1:
            raise ValueError(f'Expected a closed solid in {name}')
        return Manifold(Mesh(np.array(mesh.vertices, np.float32), np.array(mesh.faces, np.uint32)))

    print('\n5. Fixed OV5640 and XZ chain carrier on the moving X beam')
    check_cover(cover_in_print_pose(trimesh.load(folder / 'panzer-cover-x1.stl')))
    check_housing(folder)
    from itertools import combinations
    parts = {name: read(name) for name in
             ('x-camera-mount', 'panzer-cover-x1', 'ov5640-back', *CAMERA_REFERENCES)}
    for a, b in combinations(parts, 2):
        clear(f'{a} / {b}', parts[a], parts[b])
    mount = parts['x-camera-mount']
    for name, x in [('Body1', 114.), ('Body2', 126.)]:
        y = -59.975907252
        head = np.reshape(parts[name].bounding_box(), (2, 3))
        if not np.allclose(head.mean(0), [x, y, SEAT[2]-2.], atol=.002, rtol=0):
            raise ValueError(f'M5x10 location changed at {x}')
        floor = SEAT[2] - 4.5
        # The 45 degree peak over the horizontal shank reaches R2.982.
        # Check an uninterrupted outer land plus the whole head footprint.
        seat = cylinder(x, y, floor+.001, 4.498, 5.5) - cylinder(x, y, floor, 5, 3.0)
        footprint = cylinder(x, y, floor+.001, 4.498, 4.25) - cylinder(x, y, floor, 5, 2.77)
        if (footprint - mount).volume() > .02 * footprint.volume():
            raise ValueError('Excessive loss of head contact at the peaked bore')
        if (seat - mount).volume() > .001:
            raise ValueError('M5 bearing face interrupted')
        for part in parts.values():
            if part is not parts[name]:
                clear('M5 socket access', part, cylinder(x, y, floor-58, 57.999, 4.5))
        clear('M5 passage', mount, cylinder(x, y, floor-.01, 4.52, 2.74))
    frame = np.column_stack((AXES, ORIGIN))
    for sign, skip in ((1, 'Body3'), (-1, 'Body4')):
        access = Manifold.cylinder(55, 2.8, 2.8, 64).rotate([0, sign*90, 0])
        access = access.translate([sign*42.001, 0, 9.75]).transform(frame)
        for name, part in parts.items():
            if name != skip:
                clear('M3 socket access', part, access)
    # Bolt the back to the pedestal, then seat the loaded cover along the lens axis.
    for d in np.arange(0, 20.1, .25):
        for n in ['ov5640-back', 'panzer-cover-x1', 'ov5640-nut-lower', 'ov5640-nut-upper']:
            clear('Straight insertion', parts[n].translate(-d * DEPTH), mount)
    wire = cylinder(25, 0, 6., 26., 2.25).transform(frame)
    barrel = cylinder(1.4, 0, -10., 15., 5.).transform(frame)
    for name, part in parts.items():
        clear('Lead through open slot', part, wire)
        if name != 'ov5640-lens-gauge':
            clear('Ø10 barrel from PCB, 10 mm proud', part, barrel)
    gauge = parts['ov5640-lens-gauge'].transform(np.column_stack((AXES.T, -AXES.T @ ORIGIN)))
    if not np.allclose(gauge.bounding_box(), [-3.6, -5, -5, 6.4, 5, 3.5], atol=.01):
        raise ValueError('Trial lens moved')
    gap = mount.min_gap(parts['ov5640-back'], 1.)
    if gap > .002 or (mount ^ parts['ov5640-back'].translate(.05 * DEPTH)).volume() < 7:
        raise ValueError(f'Fixed backrest clearance {gap}')
    print(f'  Backrest gap {gap:.3f} mm. M3 and M5 driver paths clear on bracket.')
    print('  12 mm spacing, 4.5 mm M5 seats. 5.5 mm remains for the extrusion slot.')
    print('  Ø10 mm trial barrel 0–10 mm proud, nominal 5 mm. Straight Ø4.5 wire exit clear.')
    print('  Check real optics, board fit, cable loop, T-nuts and motion on the machine.')


if __name__ == '__main__':
    check_installed(Path(sys.argv[1]))
