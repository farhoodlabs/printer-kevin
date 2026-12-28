"""Check Kevin's installed Y carrier in SolidCraft coordinates, in millimetres.

Reads CAD exports only. Does not rebuild the chain, change the assembly or release parts.
"""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import tempfile

from manifold3d import Manifold, Mesh
import numpy as np
from scipy.optimize import least_squares
from shapely.geometry import MultiPoint
from shapely.ops import nearest_points
import trimesh


# Measured pin centres in the installed assembly. The ground end swivels.
# On the moving end, the fixed fitting and last link must stay straight.
FIRST = np.array([72.8174824, -51.8264])
LAST = np.array([35.119125, -37.067028])
PITCH = 17.
LIMIT = 55.  # adjacent bodies clear at 55°, interfere at 56° in SolidCraft
Y_MIN, Y_MAX = -6, 185
NAMES = {
    'front': 'psu-bracket-front', 'rear': 'psu-bracket-rear',
    'front_lid': 'front-shell', 'rear_lid': 'rear-shell',
    'screen': 'screen-plate', 'plate': 'sub_plate', 'nozzle': 'Dragon HF (8)',
    'bed': 'Y chain · Bed bracket', 'foot': 'Y chain · Corrected frame bracket',
    'moving': 'Y chain · Bed end', 'swivel': 'Y chain · Frame end',
    'front_screw': 'Y chain · Plate M3x12 front', 'rear_screw': 'Y chain · Plate M3x12 rear',
    'corner': '"cast_corner"@occ[2/4/6/129/170/217/222]',
    **{f'link{i}': f'Y chain · Link {i:02}' for i in range(1, 11)},
}


def reference(cli, folder):
    source = Path(__file__).resolve().parents[2] / 'parts/y-chain/kevin-y-chain.sc'
    report = folder / 'carrier.json'
    subprocess.run([cli, 'run', str(source), '--json-out', str(report), '--quiet'], check=True)
    bodies = json.loads(report.read_text())['bodies']
    check(len(bodies) == 30 and all(b['closed'] for b in bodies), 'Expected 30 closed Y-chain bodies')
    names = {b['name'] for b in bodies}
    check(all(v in names for v in NAMES.values() if v.startswith('Y chain ·')), 'Missing carrier body')
    print('Y-chain reference (HOLD). SolidCraft read 30 closed bodies including ten moving links.')


def export(assembly, cli, folder):
    commands = [
        {'command': 'file.export', 'params': {
            'bodies': [body], 'path': str(folder / f'{key}.stl'), 'chord': .008,
            'flat_faces': 'compact', 'curved_faces': 'chord'}}
        for key, body in NAMES.items()
    ]
    request = folder / 'export.json'
    request.write_text(json.dumps(commands))
    subprocess.run([cli, 'run', str(request), '--in', str(assembly),
                    '--param-check', 'strict', '--quiet'], check=True)
    return {k: trimesh.load(folder / f'{k}.stl') for k in NAMES}


def check(condition, reason):
    if not condition:
        raise ValueError(reason)


def solid(mesh):
    result = Manifold(Mesh(np.asarray(mesh.vertices, np.float32), np.asarray(mesh.faces, np.uint32)))
    check(not result.is_empty(), str(result.status()))
    return result


def solve(dy, count):
    """Try two straight runs and equal angles in the bend. Report any end mismatch separately."""
    delta = LAST + [0, dy] - FIRST

    def angles(x):
        return np.clip(x[0] + np.arange(count) * x[1], 0., 180.)

    def vectors(x):
        a = np.deg2rad(angles(x))
        return -PITCH * np.column_stack([np.sin(a), np.cos(a)])

    seed = [90 - 49 * ((count - 1) / 2 - delta[1] / (2 * PITCH)), 49]
    x = least_squares(lambda u: vectors(u).sum(0) - delta, seed, gtol=1e-12).x
    pins = np.vstack([FIRST, FIRST + vectors(x).cumsum(0)])
    check(np.linalg.norm(pins[-1] - LAST - [0, dy]) < .0001, 'Pin closure')
    return pins, angles(x)


def projected(mesh, axes):
    return MultiPoint(mesh.vertices[:, axes]).convex_hull


def arm_gap(bed, arm, current):
    # XZ projection gives a continuous lower bound. A pair of actual vertices
    # that align in Y inside travel proves that bound is attained.
    p, q = nearest_points(projected(bed, [0, 2]), projected(arm, [0, 2]))

    def matching_y(mesh, point):
        return mesh.vertices[np.linalg.norm(mesh.vertices[:, [0, 2]] - point.coords[0], axis=1) < .0001, 1]

    travel = current + matching_y(arm, q)[:, None] - matching_y(bed, p)
    hits = travel[(travel >= Y_MIN) & (travel <= Y_MAX)]
    check(hits.size, 'Projected minimum needs a new witness on the assembled arm')
    return p.distance(q), hits[np.argmin(abs(hits-current))]


def screen_clearance(m, current, bezel):
    """Check the case-mounted 25 degree screen. Local bezel uses its print frame."""
    front = Y_MAX - current
    plate = projected(m['screen'], [1, 2])
    for key, label in [('bed', 'Bed bracket'), ('moving', 'End fitting'), ('link10', 'Final moving link')]:
        # The locked last link translates with the end fitting.
        yz = m[key].vertices[:, 1:]
        sweep = np.vstack([yz + [y-current, 0] for y in (Y_MIN, Y_MAX)])
        lower = MultiPoint(sweep).convex_hull.distance(plate)
        check(lower > 0, f'Review {key} against screen plate')
        print(f'{label} to screen plate YZ lower bound {lower:.3f} mm.')
    bracket = solid(m['bed']).translate([0, front, 0])
    gap = bracket.min_gap(solid(m['screen']), 6)
    check(0 < gap < 6, 'Recheck forward screen clearance')
    print(f'Y{Y_MAX} bed bracket to back plate {gap:.3f} mm.')
    if bezel is None:
        print('SKIP private screen bezel. Supply its flat STL with --bezel.')
        return
    mesh = trimesh.load(bezel)
    check(np.allclose(mesh.bounds, [[-61.5, -35.3, 0], [61.5, 35.3, 14.34]], atol=.01),
          'Expected the 123 × 70.6 mm Waveshare front frame, face down')
    # Same placement as parts/screen-mount/build.py and front_case_and_screen.py.
    x, v, w = mesh.vertices.T
    y, z = w - 14.34, .7 - v
    c, s = np.cos(np.deg2rad(25)), np.sin(np.deg2rad(25))
    mesh.vertices = np.column_stack([73-x, 99-c*y-s*z, 34-s*y+c*z])
    check(m['bed'].bounds[1, 1] + front < mesh.bounds[0, 1], 'Recheck bezel approach')
    gap = bracket.min_gap(solid(mesh), 10)
    check(0 < gap < 10, 'Recheck bezel clearance')
    print(f'Y{Y_MAX} bed bracket to bezel {gap:.3f} mm.')


def review(m, bezel=None):
    cy = m['plate'].bounds[:, 1].mean()
    tip = m['nozzle'].vertices
    nozzle_y = tip[tip[:, 2] < tip[:, 2].min() + .01, 1].mean()
    check(abs(cy + 7.03669) < .01 and abs(nozzle_y + 29.9314) < .02, 'Recheck the bed datum')
    current = cy - nozzle_y + 90  # assume the centre of 180 mm usable area is Y90
    print('PRINT HOLD. CAD reference only. Wires, sag and installed hardware remain unverified.')
    print(f'Bed centre Y{cy:.3f}, nozzle Y{nozzle_y:.3f}. Assumed display position Y{current:.3f}.')
    pins, angles = solve(0, 10)
    for i in range(len(angles)):
        link = m[f'link{i+1}']
        # A symmetric pair of circular pivot bores on each link, nominal radius 2.5.
        for xy in pins[i:i+2]:
            radii = np.linalg.norm(link.vertices[:, :2] - xy, axis=1)
            check((abs(radii - 2.5) < .002).sum() > 20, f'Check installed pin on link {i+1}')
        check(abs(link.volume - m['link1'].volume) < 2, 'Link geometry changed')
    for name, pin in [('swivel', FIRST), ('moving', LAST)]:
        radii = np.linalg.norm(m[name].vertices[:, :2] - pin, axis=1)
        check((abs(radii - 2.5) < .002).sum() > 20, f'Check {name} end pin')
    link_radius = np.linalg.norm(m['link1'].vertices[:, :2] - FIRST, axis=1).max()
    # Even using just the starting pivot of each link, every point stays
    # within this radius. A non-reversing U puts all pins between the two ends.
    link_min_x = LAST[0] - link_radius
    for key in ('front', 'rear'):
        gap, witness = arm_gap(m['bed'], m[key], current)
        for part in ('front_screw', 'rear_screw', 'moving', 'swivel', 'foot'):
            lower = projected(m[part], [0, 2]).distance(projected(m[key], [0, 2]))
            check(lower > gap, f'Review {key} arm to {part}')
        link_gap = link_min_x - m[key].bounds[1, 0]
        check(link_gap > gap > 39, f'Review {key} arm and moving links')
        print(f'{key} arm to bed bracket minimum {gap:.3f} mm, e.g. Y{witness:.3f}. '
              f'Links alone at least {link_gap:.3f} mm away in X.')
    lid_top = max(m[k].bounds[1, 2] for k in ('front_lid', 'rear_lid'))
    print(f"Bed bracket above lid tops by at least {m['bed'].bounds[0,2]-lid_top:.3f} mm. "
          f"Link undersides by {m['link1'].bounds[0,2]-lid_top:.3f} mm.")
    screen_clearance(m, current, bezel)
    foot, lid, corner = (solid(m[k]) for k in ('foot', 'rear_lid', 'corner'))
    check((foot ^ corner).volume() < .001, 'Frame foot intersects column corner')
    print('Corrected foot clears cast corner. Foot / rear lid overlap in mm³')
    for dz in (0, 1):
        print(f'  lift {dz} mm -> {(foot ^ lid.translate([0, 0, dz])).volume():.3f}')
    for count in (10, 11):
        # A necessary reach condition independent of the equal-angle trial.
        # Walk back from a locked 180° last link at the steepest legal turn.
        minima = np.maximum(0., 180. - np.arange(count) * LIMIT)
        reach = PITCH * np.cos(np.deg2rad(minima)).sum()
        required = FIRST[1] - (LAST[1] + Y_MIN - current)
        print(f'{count} links. Rear reach upper bound {reach:.3f} mm, required {required:.3f} mm.')
        poses = [solve(y-current, count) for y in range(Y_MIN, Y_MAX+1)]
        a = np.array([pose[1] for pose in poses])
        turns = np.diff(a, axis=1, prepend=0)
        valid = (turns.max(1) <= LIMIT) & (abs(a[:, -1]-180) < 1e-5)
        # The last link runs straight forward. Bound all others by the maximum
        # vertex radius around the starting pin, including throughout a bend.
        other_pins = np.array([p[:-2, 1] for p, _ in poses])[valid]
        other_front = other_pins.max() + link_radius
        check(other_front < m['link10'].bounds[1, 1] + Y_MAX-current,
              'Another link may extend past the final link toward the screen')
        check(m['screen'].bounds[0, 1] - other_front > 28, 'Review link clearance at the screen')
        print(f'  {valid.sum()}/{len(poses)} one-mm stations fit the trial bend. '
              f'Max turn {turns.max():.2f}°. Worst fixed-end mismatch {(180-a[:,-1]).max():.2f}°.')
        if count == 10:
            check(required > reach, 'Revisit recorded ten-link reach finding')
        else:
            check(valid.all(), 'Revisit eleven-link comparison')
    print('OPEN #65 rear travel and cable routing. CLOSED #66 rear lid access accepted for compact footprint.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('assembly', type=Path, nargs='?', help='Kevin .sc with the ten-link reference installed')
    parser.add_argument('--bezel', type=Path, help='123 mm Waveshare bezel STL in print orientation')
    parser.add_argument('--cli', default=shutil.which('solidcraft-cli') or
                        '/Applications/SolidCraft.app/Contents/MacOS/solidcraft-cli')
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        reference(args.cli, Path(tmp))
        if args.assembly:
            review(export(args.assembly.resolve(), args.cli, Path(tmp)), args.bezel)
        else:
            print('SKIP installed clearances and travel. Supply the complete Kevin assembly to check them.')
