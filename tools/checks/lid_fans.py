"""Check both 4010 lids in case coordinates. Run with the front and rear build directories."""
import argparse
import math
import pickle
import sys
from pathlib import Path

import trimesh
from manifold3d import Manifold, CrossSection

if __package__:
    from .pi_mounts import solid, require_empty, cylinder, sweep, match_split_seat
else:
    from pi_mounts import solid, require_empty, cylinder, sweep, match_split_seat
from print_hold import NOTICE


def box(x, y, z, X, Y, Z):
    return Manifold.cube((X-x, Y-y, Z-z)).translate((x, y, z))


def lid_seat(base, x, y, angle, z, *, short_entry=False):
    """Check a side-loaded DIN 562 nut. In seat coordinates +X faces the entry."""
    seat = base.translate((-x, -y, -z)).rotate((0, 0, -angle))
    tag = f'Lid seat {x:g},{y:g} '
    nut = box(-2.75, -2.75, 0, 2.75, 2.75, 1.8)
    for path in sweep(nut, (18, 0, 0), (-.1, 0, 0), (0, 0, 0), (0, 0, .6)):
        require_empty(seat ^ path, tag+'insertion and pickup')
    if (seat ^ nut.rotate((0, 0, 45))).volume() < 1:
        raise ValueError(tag+'nut can rotate')
    require_empty(seat ^ box(-2.84, -2.99, .01, 2.79, 2.99, 2.39), tag+'seat')
    lip, half = (3.4, 3.30) if short_entry else (4.5, 3.55)
    require_empty(seat ^ box(lip-.06, -half, .01, lip-.01, half, 2.39), tag+'flare')
    require_empty(box(-3.55, -2.85, .01, -2.86, 2.85, 2.39) - seat, tag+'flat stop')
    # #61. A valid screw path alone also passes the old, unsupported circular roof.
    require_empty(seat ^ box(-1.79, -2.99, 2.39, 1.79, 2.99, 2.59), tag+'first opening')
    require_empty(seat ^ box(-1.79, -1.79, 2.59, 1.79, 1.79, 2.79), tag+'cross opening')
    for side in (-1, 1):
        land = box(1.81, -2.98, 2.41, 2.74, 2.98, 2.79)
        cross = box(-1.79, 1.81, 2.61, 1.79, 2.74, 2.79)
        require_empty((land if side == 1 else land.mirror((1, 0, 0))) - seat, tag+'bearing')
        require_empty((cross if side == 1 else cross.mirror((0, 1, 0))) - seat, tag+'cross span')
    require_empty(seat ^ cylinder(0, 0, -1, 5, 1.69), tag+'M3 bore')
    # The installed legacy front shell needs a local Ø3.42 continuation across
    # its faceted bore. The inner gauge encloses it including chord tolerance.
    roof = cylinder(0, 0, 2.81, 3.01, 2.5) - cylinder(0, 0, 2.8, 3.1, 1.72)
    require_empty(roof - seat, tag+'round roof')


def hardware(lid, fan, x, y):
    """The local +X direction runs away from the bed extrusion in both cases."""
    window = CrossSection.square((40, 40)).translate((x-20, y-20))
    for z in (57.1, 58.5, 59.9):
        apertures = (window - lid.slice(z)).decompose()
        areas = [a.area() for a in apertures]
        if (len(areas) != 23 or sum(abs(a-29) < .02 for a in areas) != 19
                or sum(abs(a-30.66) < .02 for a in areas) != 4):
            raise ValueError(f'Expected 19 openings and 4 M3 seats at Z{z}')
    for j in range(-2, 3):
        for i in range(5-abs(j)):
            u = x + 7.2 * (i - 2 + abs(j)/2)
            v = y + 6.3 * j
            require_empty(lid ^ cylinder(u, v, 52.99, 60.01, 2.7), 'Obstructed vent')
    expected = box(x-20, y-20, 43, x+20, y+20, 53)
    require_empty((fan-expected) + (expected-fan), 'Wrong fan position')
    require_empty(lid ^ cylinder(x, y, 52.99, 56.99, 18.18), 'Rotor relief')
    for path in sweep(expected, (0, 0, -35), (0, 0, 0)):
        require_empty(lid ^ path, 'Fit fan from inside detached lid')

    installed = fan
    for u in (x-16, x+16):
        for v in (y-16, y+16):
            def pin(lo, hi, r):
                return cylinder(u, v, lo, hi, r)

            def slot(a, b, lo, hi):
                return box(u-a, v-b, lo, u+a, v+b, hi)

            nut = Manifold.cylinder(2.4, 5.5/math.sqrt(3), 5.5/math.sqrt(3), 6)
            placed = nut.rotate((0, 0, 30)).translate((u, v, 55.6))
            for path in sweep(placed, (0, 0, 8), (0, 0, 0)):
                require_empty(path ^ lid, 'Load nut from outside')
            if (nut.translate((u, v, 55.6)) ^ lid).volume() < .05:
                raise ValueError('M3 hex nut can spin')
            # The first bridge closes the two sides of the seat, the next the two ends.
            require_empty(slot(2.94, 1.69, 55.401, 55.601) ^ lid, 'First bridge slot')
            require_empty(slot(1.79, 1.79, 55.201, 55.401) ^ lid, 'Second bridge square')
            require_empty((slot(1.7, 2.39, 55.41, 55.59) - slot(1.8, 1.81, 55.4, 55.6)) - lid,
                          'First bridge missing')
            require_empty((slot(2.65, 1.69, 55.21, 55.39) - slot(1.81, 1.8, 55.2, 55.4)) - lid,
                          'Second bridge missing')
            require_empty((pin(53.01, 55.19, 3.1) - pin(53, 55.2, 1.71)) - lid, 'Bearing wall')
            require_empty(pin(53, 55.2, 1.69) ^ lid, 'M3 clearance bore')
            tip = 43 + 16
            shank = pin(43, tip, 1.5)
            head = pin(40, 43, 2.75)
            require_empty((shank + pin(10, 43, 2.75)) ^ lid, 'M3×16 and key path')
            if not 55.6 + 2.4 + .5 <= tip <= lid.bounding_box()[5] - .999:
                raise ValueError('Check nut engagement and tip recess')
            installed += head
    print(f'4010 at ({x:g}, {y:g}). 19 open cells, 551 mm². Four external M3 seats, '
          'two bridge steps, M3×16 and key paths clear. Nominal tip recess 1 mm.')
    return installed


def front(folder, assembly=None):
    print(NOTICE)
    with (folder/'ref.pkl').open('rb') as stream:
        parts = pickle.load(stream)['parts']
    base = solid(trimesh.load(assembly/'front-base.stl' if assembly else folder/'assembled-bottom.stl'))
    lid = solid(trimesh.load(assembly/'front-lid.stl' if assembly else folder/'assembled-top.stl'))
    fan = solid(trimesh.load(folder/'ref-fan.stl'))
    installed = hardware(lid, fan, 88, 31)
    pi = sum((solid(p) for p in parts.values()), Manifold())
    for x, y, angle, z in [(128, 33.5, 180, 22.4), (7.25, 56, 0, 50.4),
                           (117.5, 13.25, 90, 50.4)]:
        lid_seat(base, x, y, angle, z, short_entry=True)
        match_split_seat(base, x, y, angle, z)
        shank = cylinder(x, y, 17 if x == 128 else 50, 60, 1.5)
        require_empty(shank ^ (base + lid + pi + fan), 'Front lid M3 path')
    print('Three front lid seats, DIN 562 nut paths, flat stops, two bridge steps and M3 screws clear.')
    fixed = base + pi
    for dz in (0, .2, 1, 3, 5, 10, 15, 20, 30, 45, 60):
        require_empty((lid + installed).translate((0, 0, dz)) ^ fixed, 'Front lid lift')
    print(f'Pi envelope to fan {fan.min_gap(pi, 30):.2f} mm, including heads '
          f'{installed.min_gap(pi, 30):.2f} mm. Front base and Pi clear at 11 heights.')


if __name__ == '__main__':
    from rear_case_fans import check
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('front_build', type=Path)
    parser.add_argument('rear_build', type=Path)
    parser.add_argument('--assembly', type=Path)
    args = parser.parse_args()
    front(args.front_build, args.assembly)
    check(args.rear_build, args.assembly)
