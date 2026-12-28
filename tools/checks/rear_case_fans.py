"""Check four 2510 pockets, grilles, board and lid. Usage: rear_case_fans.py BUILD [--assembly DIR]
Assembly inputs are world-coordinate assembly-base.stl and assembly-lid.stl.
"""
import argparse
import math
from pathlib import Path
import pickle

import numpy as np
import trimesh
from manifold3d import Manifold, CrossSection

if __package__:
    from .lid_fans import hardware, lid_seat
    from .pi_mounts import solid, require_empty
else:
    from lid_fans import hardware, lid_seat
    from pi_mounts import solid, require_empty
from print_hold import NOTICE

CENTRES = (29.85, 56.65, 83.45, 110.25)


def box(x, y, z, X, Y, Z):
    return Manifold.cube((X-x, Y-y, Z-z)).translate((x, y, z))


def pin(r, z, h, sides=64):
    return Manifold.cylinder(h, r, r, sides).translate((0, 0, z))


def y_pin(x, z, start, end, radius, sides=64, angle=0):
    return pin(radius, 0, end-start, sides).rotate((0, 0, angle)).rotate((-90, 0, 0)).translate((x, start, z))


def sweep(part, offset):
    # Only for convex gauges.
    return Manifold.batch_hull([part, part.translate(offset)])


def clear(label, a, b):
    require_empty(a ^ b, label)


def check_lid_bevel(lid):
    # Compare both 45° faces with the original end sections. The old check
    # accepted a solid roof even with a 0.43 mm setback at both ends.
    outer = 183.83
    inner = outer - 3 * math.sqrt(2)
    x0, x1 = 17.9, 119.8
    profile = CrossSection([[(120.5, 57), (inner-57, 57), (131, inner-131),
                             (131, 46), (136, 46), (136, outer-136),
                             (outer-60, 60), (120.5, 60)]])
    expected = profile.extrude(x1-x0).transform([[0, 0, 1, x0], [1, 0, 0, 0], [0, 1, 0, 0]])
    actual = lid ^ box(x0, 120.5, 46, x1, 137, 60.2)
    missing, extra = abs((expected-actual).volume()), abs((actual-expected).volume())
    if max(missing, extra) > .02:
        raise ValueError(f'Rear lid bevel differs by {missing:.3f} mm³ missing and {extra:.3f} mm³ extra')
    print('Rear lid bevel flush at both ends. 45° faces and 3 mm wall across the former vents.')


def grille(base, lid):
    check_lid_bevel(lid)
    # #58. A fan or bolt cut that breaks through the lid must fail the check.
    require_empty(box(20, 111, 57.1, 119, 122, 59.98) - lid, 'Broken top face')
    bevel = sweep(box(20, 122.7, 58.2, 119, 122.75, 59.95), (0, 12.9, -12.9))
    require_empty(bevel - lid, 'Broken upper bevel')
    # In this section the rear elevation has coordinates X, -Z. Exclude the nut seats.
    rear = base.rotate((90, 0, 0))
    for depth in (133.65, 134.8, 135.95):
        face = rear.slice(depth)
        for x in CENTRES:
            # Both grilles and nut recesses count as voids. Count full cells only.
            window = CrossSection.square((21, 21)).translate((x-10.5, -40.7))
            cells = [c for c in (window-face).decompose() if 28.9 < c.area() < 29.1]
            if len(cells) != 7:
                raise ValueError(f'X{x} Y{depth} has {len(cells)} intact grille cells, expected 7')
    for x in CENTRES:
        for dx, dz in [(0, 0), (-7.2, 0), (7.2, 0), (-3.6, -6.3), (3.6, -6.3),
                       (-3.6, 6.3), (3.6, 6.3)]:
            clear('Grille path', base, y_pin(x+dx, 30.2+dz, 126.9, 137, 2.7))
    print('Continuous roof and bevel. 4 banks of 7 clear cells, 203 mm² per bank at the face.')


def pocket(base, x):
    frame = box(x-12.5, 117, 17.7, x+12.5, 127, 42.7)
    clear('Fan insertion from above', base, sweep(frame, (0, 0, 48)))
    clear('Side play', base, box(x-12.79, 117, 17.71, x+12.79, 126.99, 42.7))
    require_empty(box(x-12.45, 121, 16, x+12.45, 126.95, 17.69)-base, 'Fan ledge')
    for s in (-1, 1):
        side = x+s*13.05
        require_empty(box(side-.21, 123.4, 18, side+.21, 126.9, 26.4)-base, 'Side stop')
        u, z = x+s*10, 30.2+s*10
        # 10 mm frame, 2.6 bearing wall, 2.4 nut, 1 mm of screw beyond the nut.
        nut = y_pin(u, z, 129.6, 142, 5.5/math.sqrt(3), 6, 30)
        clear('Rear insertion of hex nut', base, nut)
        turned = y_pin(u, z, 129.7, 131.9, 5.5/math.sqrt(3), 6)
        if (base ^ turned).volume() < .05:
            raise ValueError('Nut turns freely')
        land = y_pin(u, z, 127.01, 129.59, 2.7) - y_pin(u, z, 127, 130, 1.71)
        require_empty(land - base, 'Nut bearing wall')
        clear('M3×16 shank', base, y_pin(u, z, 117, 133, 1.5))
        clear('M3 head', base, y_pin(u, z, 114, 117, 2.75))
        clear('Short key before board', base, y_pin(u, z, 34, 114, 2))
    print(f'X{x:g} ledge, stops, frame drop, two rear hex paths, M3×16 and short key clear.')


def check(folder, assembly=None):
    print(NOTICE)
    with (folder/'ref.pkl').open('rb') as stream:
        ref = pickle.load(stream)['ref']
    def shell(side):
        if assembly:
            name = 'base' if side == 'bottom' else 'lid'
            m = solid(trimesh.load(assembly/f'assembly-{name}.stl'))
            return m.transform([[1, 0, 0, 0], [0, -1, 0, -30], [0, 0, 1, 0]])
        return solid(trimesh.load(folder/f'build-frame-{side}.stl'))

    base, lid = shell('bottom'), shell('top')
    grille(base, lid)
    for x in CENTRES:
        pocket(base, x)
    sample = solid(trimesh.load(folder/'kevin-2510-pocket-sample.stl'))
    sample = sample.transform([[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 1, 0]])
    crop = base ^ box(42.6, 110, -1, 70.7, 137, 46)
    if max(abs((crop-sample).volume()), abs((sample-crop).volume())) > .02:
        raise ValueError('Fan sample differs from second pocket')
    print('Fan sample matches second pocket.')
    pocket(sample, CENTRES[1])
    fans = solid(ref['fan25'])
    heads = sum((y_pin(x+s*10, 30.2+s*10, 114, 117, 2.75)
                 for x in CENTRES for s in (-1, 1)), Manifold())
    fixed = base + fans + heads
    for key in ('pcb', 'drivers', 'sinks', 'plugs'):
        for item in ref[key].split():
            clear('Board drop '+key, fixed, sweep(solid(item), (0, 0, 65)))
    plugs = solid(ref['plugs'])
    print(f'SKR drop clear. Plugs to fan {plugs.min_gap(fans, 15):.2f} mm, to head {plugs.min_gap(heads, 15):.2f} mm.')
    board = sum((solid(ref[k]) for k in ('pcb', 'drivers', 'sinks', 'plugs')), Manifold())
    fan40 = solid(ref['fan'])
    clear('Exhaust', fan40, lid)
    lidset = lid + hardware(lid, fan40, 110, 41.5)
    # Sample the nonconvex shells separately from the board drop.
    installed = fixed + board
    for dz in (0, .2, 1, 3, 5, 10, 15, 20, 30, 45, 60):
        clear(f'Lid lift {dz}', lidset.translate((0, 0, dz)), installed)
    print('Lid with exhaust clears case, fan frames, heads and board at 11 heights. Baffle detached.')
    for x, y, angle, z in [(128, 120, 180, 22.4), (85, 13.25, 90, 50.4),
                           (110.75, 13.25, 90, 50.4), (9.5, 104.75, 0, 50.4)]:
        lid_seat(base, x, y, angle, z, short_entry=x == 128)
        start = 16.99 if x == 128 else 50
        clear('Lid screw', installed + lidset, pin(1.5, start, 60-start).translate((x, y, 0)))
    post = solid(trimesh.load(folder/'kevin-rear-lid-nut-sample.stl'))
    post = post.transform([[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 1, 20.4]])
    lid_seat(post, 128, 120, 180, 22.4, short_entry=True)
    section = base ^ box(124.55, 113.5, 20.4, 134.5, 126.5, 29.16)
    if max(abs((section-post).volume()), abs((post-section).volume())) > .02:
        raise ValueError('Sample differs from split lid post')
    print('Four DIN 562 lid seats, flat stops, bearing faces and two bridge steps. Split post matches sample.')
    for y in (83, 115):
        bore = pin(1.98, 132.5, 4).rotate((0, 90, 0)).translate((0, y, 48.5))
        clear('Baffle insert depth', lid, bore)
    clear('Y wire', fixed + lid, y_pin(13, 33.16, 113, 138, 3.5))
    print('Four lid screws and nut entries, upper baffle bores and Ø7 Y wire gauge clear.')
    for side in ('bottom', 'top'):
        mesh = trimesh.load(folder/f'kevin-rear-case-{side}.stl')
        if mesh.body_count != 1 or abs(mesh.bounds[0, 2]) > .001:
            raise ValueError('Check '+side+' print mesh')
        bed = mesh.area_faces[mesh.triangles[:, :, 2].max(axis=1) < .001].sum()
        if bed < 10000:
            raise ValueError('Check '+side+' orientation')
        body = solid(mesh)
        prev = None
        for height in np.arange(.1, mesh.extents[2], .2):
            layer = body.slice(height)
            if prev is not None:
                for piece in layer.decompose():
                    if (piece ^ prev).is_empty():
                        raise ValueError(f'{side} floating at Z{height:.2f}, {piece.bounds()}')
            prev = layer
        print(f'{side} bed contact {bed:.1f} mm². No isolated starts at 0.20 mm.')
    print('PRINT HOLD. Check actual fans, pockets, board, wires, full removal and cooling.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    parser.add_argument('--assembly', type=Path)
    args = parser.parse_args()
    check(args.folder, args.assembly)
