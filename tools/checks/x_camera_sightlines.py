"""Sample nozzle visibility and the fixed X saddle clearances on Kevin.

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
from x_camera import AXES, DEPTH, LENS, CAMERA_REFERENCES, ORIGIN, SADDLE, SEAT, box as block, clear
from manifold3d import Manifold
from x_drive import GANTRY, MOTOR, solid

CAMERA = ('x-camera-mount', 'ov5640-back', 'panzer-cover-x1', *CAMERA_REFERENCES)
CABLE_ONLY = {n: GANTRY[n] for n in ('beam', 'rail')}
MOVING = {
    'cage': MOTOR['cage'], 'face': MOTOR['motor-face'], 'chain': MOTOR['chain'],
    'motor': '"Middle"@occ[2/4/6/320/395/402/412]', 'plug': '"Plug"@occ[2/4/6/320/395/402/407]',
    'motor-back': '"Bottom"@occ[2/4/6/320/395/402/403]',
    'plate': 'x_plate', 'end': 'X end cap', 'belt': 'kevin-fbs-belt',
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
    'duct': 'duct 1.0', 'front': 'FRONT_1.0', 'fan': '5015 fan',
    'back': 'kevin-fbs-backplate', 'left': 'kevin-fbs-panel-left', 'right': 'kevin-fbs-panel-right',
    **{f'hot{i}': 'Dragon HF' + (f' ({i})' if i > 1 else '') for i in range(1, 12)},
}


def cable_gauges():
    """Saddle axes run along the housing, across the neck, and down from the beam."""
    frame = np.column_stack((SADDLE, SEAT))
    # A straight tail can be fed from either side with the beam raised.
    for u in (44.1, 50.8):
        yield 'Feed', block([u-.7, -20.7, -22], [u+.7, -16.9, 41.5]).transform(frame)
        yield 'Band', block([u-.7, -20.7, -2.5], [u+.7, -16.9, 16.8]).transform(frame)
    yield 'Head', block([38.45, -22.05, -5.6], [44.95, -15.55, -.01]).transform(frame)
    yield 'Return', block([43.45, -20.6, 15.51], [51.45, -17.0, 16.8]).transform(frame)

    # Trial lead from the shell outlet to just outside ZX_BASE. Ease the rise
    # through a half turn of radius 11.225 and lay the lead over the 4.7 mm land.
    axis = SADDLE.T @ DEPTH
    start = SADDLE.T @ (ORIGIN-SEAT) + [25, 0, 0]
    q = start + 23*axis
    path = [start + 9*axis]
    for a in np.linspace(0, np.pi, 29):
        t = a / np.pi
        w = q[2] + (q[2]+2.35)*(2*t-3)*t*t + 11.225*np.pi*axis[2]/axis[1]*t*(1-t)**2
        path.append([36.225-11.225*np.cos(a), q[1]+11.225*np.sin(a), w])
    p0 = np.array([47.45, -21.5, -2.35])
    p1 = p0 - [0, 21, 0]
    p2 = SADDLE.T @ ([164., -96., 246.] - SEAT)
    p3 = SADDLE.T @ ([151., -107., 250.] - SEAT)
    for t in np.linspace(0, 1, 26):
        path.append((1-t)**3*p0 + 3*t*(1-t)**2*p1 + 3*t*t*(1-t)*p2 + t**3*p3)
    # Add 0.05 mm radially to the nominal wire for the faceted capsules.
    ball = Manifold.sphere(2.30, 32)
    for a, b in zip(path, path[1:]):
        yield 'Lead', (ball.translate(a) + ball.translate(b)).hull().transform(frame)


def check_cable(parts, tip_z):
    mount = parts['x-camera-mount']
    land = block([45.11, -21.0, .46], [49.79, -16.6, 15.04])
    if (land.transform(np.column_stack((SADDLE, SEAT))) - mount).volume() > .001:
        raise ValueError('Missing 4.7 mm central tie land')
    for tag, gauge in cable_gauges():
        a, b = np.reshape(gauge.bounding_box(), (2, 3))
        for name in (*CAMERA, *MOVING, *FIXED, *CABLE_ONLY):
            lo, hi = a.copy(), b.copy()
            test = gauge
            if name in FIXED:
                # Service access at Z80. Trim the free tail before moving Z.
                z0, z1 = (80, 80) if tag == 'Feed' else (-5, 180)
                lo[2] += BED[5]+z0-tip_z
                hi[2] += BED[5]+z1-tip_z
                test = box(*lo, *hi)
            part = parts[name]
            low, high = np.reshape(part.bounding_box(), (2, 3))
            if np.any((lo > high) | (hi < low)):
                continue
            clear(f'{tag} against {name}', test, part)
    print('  Both tie slots pass a 3.8 × 1.4 mm tail gauge at Z80, 22 mm above and 26 mm below.')
    print('  Return and 6.5 × 6.5 × 5.6 mm inboard head gauges clear. Central land 4.7 mm.')
    print('  Ø4.5 trial loop clears to XYZ (151, −107, 250) before ZX_BASE. 11.2 mm trial bend radius.')
    print('  Verify cable flexibility, slack, lock size and actual chain entry on the machine.')


def check(folder):
    parts = {k: solid(folder / (k + '.stl')) for k in (*CAMERA, *FIXED, *MOVING, *HEAD, *CABLE_ONLY)}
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
            if g < .01:
                raise ValueError(f'Check clearance of {k} and {n}')
    check_cable(parts, center[2])
    # X0 is towards the column. Include 4 mm of travel past the print area.
    test_x = np.arange(-104.5, 79.51, 1.)
    delta = np.zeros((len(test_x), 3))
    delta[:, 0] = test_x - center[0]
    target = center + delta - [0., 0., .2]
    xy = np.mgrid[BED[0]:BED[3]:185j, BED[1]+HOME:BED[4]+FWD:376j].reshape(2, -1).T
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
        def field(points):
            rays = (points-eye) @ AXES
            r = np.linalg.norm(rays[:, :2], axis=1)
            angles = np.degrees(np.arctan2(r, -rays[:, 2]))
            required = 2*np.max(abs(rays[:, :2]*angles[:, None]/np.maximum(r[:, None], 1e-12)), axis=0)
            if np.any(required > available):
                raise ValueError(f'{protrusion} mm projection needs {required}°, exceeds {available}°')
            return required
        field(np.vstack((lip, target)))
        first, high = (field(np.column_stack((xy, np.full(len(xy), center[2]-height))))
                       for height in (.2, 180.))
        print(f'  {protrusion:2d} mm proud, {len(test_x)}/{len(test_x)} nozzle lip and sheet rays clear.'
              f' FOV at Z0.2 {first[0]:.1f} × {first[1]:.1f}°, Z180 {high[0]:.1f} × {high[1]:.1f}°')
    print('No measured optics, print, actual harness, nozzle sock or moving chain simulated. PRINT HOLD.')


if __name__ == '__main__':
    with TemporaryDirectory() as d:
        names = {n: n for n in CAMERA}
        export_bodies(Path(sys.argv[1]).resolve(), Path(d), {**names, **MOVING, **FIXED, **HEAD, **CABLE_ONLY})
        check(Path(d))
