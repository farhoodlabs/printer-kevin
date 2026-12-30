"""Sample nozzle visibility and the fixed XZ carrier clearances on Kevin.

python3 tools/checks/x_camera_sightlines.py cad/kevin-printer.sc
The trial ray starts on the optical axis at the barrel face. The true entrance
pupil, focus, optical crop, part geometry and cable movement remain unknown.
"""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

import numpy as np
import trimesh

from solidcraft_design import export_bodies
from travel import BED, HOME, FWD, box
from x_camera import AXES, DEPTH, LENS, CAMERA_REFERENCES, ORIGIN, box as block, clear, cylinder
from manifold3d import Manifold
from x_drive import GANTRY, MOTOR, solid

CAMERA = ('x-camera-mount', 'ov5640-back', 'panzer-cover-x1', *CAMERA_REFERENCES)
CABLE_ONLY = {n: GANTRY[n] for n in ('beam', 'rail')}
NUTS = {n: MOTOR[n] for n in ('chain-nut-1', 'chain-nut-2')}
MOVING = {
    'cage': MOTOR['cage'], 'face': MOTOR['motor-face'], 'chain': MOTOR['chain'],
    'motor': '"Middle"@occ[2/4/6/320/395/402/412]', 'plug': '"Plug"@occ[2/4/6/320/395/402/407]',
    'motor-back': '"Bottom"@occ[2/4/6/320/395/402/403]',
    'plate': 'x_plate', 'end': 'X end cap', 'belt': GANTRY['belt'],
    'cart': '"MGN15H carriage body"@occ[2/4/6/129/164/165]',
    **{f'plate-{i}': f'"DIN 912 M3 8 mm"@occ[2/4/6/320/{i}]' for i in [329, 336]},
}
FIXED = {
    'drive-b': 'Z_DRIVE_B', 'drive-c': 'Z_DRIVE_C', 'drive-a': 'MAIN_BODY',
    'arm-a': 'MOTOR_ARM_A', 'arm-b': 'MOTOR_ARM_B', 'z-motor': 'Middle (1)',
    'z-top': 'Top (1)', 'z-bottom': 'Bottom (1)', 'z-plug': 'Plug (1)',
    'pulley': 'GT2 80T Pulley Powge', 'side-a': 'SIDE_BRACE', 'side-b': 'SIDE_BRACE_B',
    'shield': 'BELT_GUARD_125MM', 'holder': 'dj-spool-holder-front-mount',
    'guide': 'filament-guide-belted-z-v2', 'rear': 'rear-shell',
}
HEAD = {
    'lower': 'LOW_DOUBLE_MAIN', 'brace': '5015_BRACE', 'spacer': '5015_SPACER',
    'probe': 'BL-touch v3.x(Mirror)', 'bracket': 'bl_touch_mount(Mirror)',
    'frontfan': '4010 FAN', 'xcar': 'MGN12C carriage body', 'grabber': 'x-belt-grabber-9mm',
    'duct': 'duct 1.0', 'front': 'FRONT_1.0', 'fan': '5015 fan',
    'back': 'kevin-fbs-backplate', 'left': 'kevin-fbs-panel-left', 'right': 'kevin-fbs-panel-right',
    **{f'hot{i}': 'Dragon HF' + (f' ({i})' if i > 1 else '') for i in range(1, 12)},
}


def cable_gauges():
    """Trial lead exits below the motor, turns under it and rises to the XZ tie."""
    for x in (121.3, 129.4):
        yield 'Feed', block([x-.7, -130, 214.55], [x+.7, -106.8, 217.85])
    yield 'Return', block([120.6, -108.1, 214.55], [130.1, -106.7, 217.85])
    yield 'Band', block([120.6, -123, 214.55], [130.1, -121.6, 217.85])
    yield 'Lock', block([128.1, -123, 213.2], [134.6, -116.5, 219.2])

    start = ORIGIN + 25*AXES[:, 0]
    radius = 14.
    aimed = np.arctan2(DEPTH[1], DEPTH[0])
    rear_y = -118.85
    distance = (rear_y + radius*(1+np.cos(aimed)) - start[1]) / DEPTH[1]
    tangent = start + distance*DEPTH
    cx = tangent[0] + radius*np.sin(aimed)
    path = [start + 9*DEPTH]
    for a in np.linspace(aimed+np.pi/2, -np.pi/2, 42):
        path.append([cx+radius*np.cos(a), rear_y+radius*(1+np.sin(a)), tangent[2]])
    for a in np.linspace(0, np.pi/2, 25):
        path.append([125.35+16*(1-np.sin(a)), rear_y, tangent[2]+16*(1-np.cos(a))])
    path.append([125.35, rear_y, 234.])
    ball = Manifold.sphere(2.30, 32)
    for a, b in zip(path, path[1:]):
        yield 'Lead', (ball.translate(a) + ball.translate(b)).hull()


def check_chain(parts):
    mount = parts['x-camera-mount']
    base = parts['chain']
    clear('Chain base seat', mount, base)
    if mount.min_gap(base, 1) > .01 or (base.translate([0, 0, -.2]) ^ mount).volume() < 15:
        raise ValueError('Chain base does not bear on the carrier')
    for name, x in zip(NUTS, (132.83252, 116.83252)):
        bounds = np.reshape(parts[name].bounding_box(), (2, 3))
        expected = [x, -91.34007, 233.98826]
        if not np.allclose(bounds.mean(0), expected, atol=.005):
            raise ValueError(f'{name} moved')
        clear(name, parts[name], mount)
        clear('M3x16 shank', cylinder(x-.06465, -91.34007, 231.70, 16, 1.5), mount)
        nut = block([-2.75, -2.75, -.9], [2.75, 2.75, .9])
        clear('Rear nut entry', block([x-2.75, -126, 233.09], [x+2.75, -88.59, 234.89]), mount)
        for test in (nut.rotate([0, 0, 45]), nut.translate([0, 1, 0]), nut.translate([0, 0, 1])):
            if (test.translate(expected) ^ mount).volume() < .1:
                raise ValueError(f'{name} missing restraint')
    print('  ZX_BASE bears on carrier. Thin 5.5 × 5.5 × 1.8 nuts load from rear. M3×16 paths clear.')


def check_cable(parts, tip_z):
    land = block([123.1, -115.8, 214.6], [127.6, -110.6, 217.8])
    if (land - parts['x-camera-mount']).volume() > .001:
        raise ValueError('Missing central tie land')
    for tag, gauge in cable_gauges():
        lower, upper = np.reshape(gauge.bounding_box(), (2, 3))
        for name in (*CAMERA, *MOVING, *FIXED, *CABLE_ONLY, *NUTS):
            lo, hi = lower.copy(), upper.copy()
            test = gauge
            if name in FIXED:
                lo[2] += BED[5]-5-tip_z
                hi[2] += BED[5]+180-tip_z
                test = box(*lo, *hi)
            part = parts[name]
            low, high = np.reshape(part.bounding_box(), (2, 3))
            if np.any((lo > high) | (hi < low)):
                continue
            clear(f'{tag} against {name}', test, part)
    print('  3.3 × 1.4 mm band, return and lock gauges clear. Trial Ø4.5 lead ends below chain.')
    print('  Verify real lead bends, tie threading, strain relief and chain entry on the machine.')


def check(folder):
    parts = {k: solid(folder / (k + '.stl')) for k in (*CAMERA, *FIXED, *MOVING, *HEAD, *CABLE_ONLY, *NUTS)}
    nozzle = trimesh.load(folder / 'hot8.stl')
    tip = nozzle.vertices[nozzle.vertices[:, 2] < nozzle.bounds[0, 2] + .001]
    center = (tip.min(0) + tip.max(0)) / 2
    print('Nozzle centre', center.round(3), 'lens gauge', LENS, 'offset', round(LENS[2]-center[2], 2))
    # Against stationary parts, keep the box swept through all allowed Z.
    # Bound distances first so thread surfaces don't dominate the search.
    low = BED[5] - 5 - center[2]

    def gap(k, n):
        m, b = parts[k], parts[n]
        lo, hi = np.reshape(m.bounding_box(), (2, 3))
        if n in FIXED:
            lo[2] += low
            hi[2] += BED[5]+180-center[2]
            m = box(*lo, *hi)
        lower, upper = np.reshape(b.bounding_box(), (2, 3))
        bound = np.linalg.norm(np.maximum(0., np.maximum(lower - hi, lo - upper)))
        return 2. if bound >= 2. else m.min_gap(b, 2.)
    for group in (MOVING, FIXED):
        print('Moving' if group is MOVING else 'Fixed across Z −5…180, swept boxes')
        for n in group:
            g, k = min((gap(k, n), k) for k in CAMERA)
            print(f'  {n} to {k}: {g:.3f} mm' if g < 2 else f'  {n} ≥ 2 mm')
            if g < .01 and (n, k) != ('chain', 'x-camera-mount'):
                raise ValueError(f'Check clearance of {k} and {n}')
    check_chain(parts)
    check_cable(parts, center[2])
    # The lens-side lip can pass below the sheet at minimum Z. The plate
    # translates only in Y, so X separation protects the full stroke.
    clearance = min(parts[k].bounding_box()[0] for k in CAMERA) - BED[3]
    if clearance <= 0:
        raise ValueError('Camera enters swept bed width')
    print(f'  Camera assembly is {clearance:.2f} mm outside the bed in X.')
    if abs(LENS[2]-center[2]-8.) > .005:
        raise ValueError('Expected the lens 8 mm above the nozzle')
    # Check the motor end with 4 mm beyond the print area.
    gaps = []
    for name in HEAD:
        head = parts[name].translate([79.5-center[0], 0, 0])
        for k in CAMERA:
            clear(f'{name} at X limit against {k}', head, parts[k])
            gaps.append((head.min_gap(parts[k], 5.), name, k))
    g, component, part = min(gaps)
    print(f'  At motor end X79.5, nearest head gap {g:.3f} mm, {component} to {part}.')
    # X0 is towards the column. Include 4 mm of travel past the print area.
    test_x = np.arange(-104.5, 79.51, 1.)
    delta = np.zeros((len(test_x), 3))
    delta[:, 0] = test_x - center[0]
    target = center + delta - [0., 0., .2]
    xy = np.mgrid[BED[0]:BED[3]:185j, BED[1]+(HOME+FWD)/2:BED[4]+(HOME+FWD)/2:185j].reshape(2, -1).T
    available = 160. * np.array([4., 3.]) / 5
    print('Assumed uncropped 160° diagonal equidistant lens, 4:3 landscape, 128° × 96°.')
    for protrusion in range(11):
        eye = LENS + (5 - protrusion)*DEPTH
        unit = eye[:2] - target[:, :2]
        unit /= np.linalg.norm(unit, axis=1)[:, None]
        lip = target + np.column_stack((.50*unit, np.full(len(unit), .19)))
        hits = []
        for k in (*HEAD, *MOVING, 'x-camera-mount', 'panzer-cover-x1'):
            obj = parts[k]
            for t in (lip, target):
                for point, dx in zip(t, delta):
                    if k not in HEAD:
                        dx = 0
                    if obj.ray_cast(point-dx, eye-dx):
                        hits.append((k, point[0]))
        if hits:
            raise ValueError(f'{protrusion} mm projection, blocked: {hits[:3]}')
        # Center-to-edge angular coordinates for a hypothetical equidistant lens.
        def field(points, require=True):
            rays = (points-eye) @ AXES
            r = np.linalg.norm(rays[:, :2], axis=1)
            angles = np.degrees(np.arctan2(r, -rays[:, 2]))
            angles_xy = abs(rays[:, :2]*angles[:, None]/np.maximum(r[:, None], 1e-12))
            required = 2*np.max(angles_xy, axis=0)
            if require and np.any(required > available):
                raise ValueError(f'{protrusion} mm projection needs {required}°, exceeds {available}°')
            return required, 100*np.mean(np.any(angles_xy > available/2, axis=1))
        field(np.vstack((lip, target)))
        first, _ = field(np.column_stack((xy, np.full(len(xy), center[2]-.2))))
        print(f'  {protrusion:2d} mm proud, {len(test_x)}/{len(test_x)} nozzle and lip rays clear.'
              f' Centered bed at Z0.2 requires {first[0]:.1f} × {first[1]:.1f}°')
        if protrusion == 5:
            for height in (38, 39, 60, 90, 180):
                _, crop = field(np.column_stack((xy, np.full(len(xy), center[2]-height))), False)
                print(f'    Centered bed grid outside frame at Z{height} mm: {crop:.2f}%')
    print('No measured optics, print, actual harness, nozzle sock or moving chain simulated. PRINT HOLD.')


if __name__ == '__main__':
    with TemporaryDirectory() as d:
        names = {n: n for n in CAMERA}
        export_bodies(Path(sys.argv[1]).resolve(), Path(d), {**names, **MOVING, **FIXED, **HEAD, **CABLE_ONLY, **NUTS})
        check(Path(d))
