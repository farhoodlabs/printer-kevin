"""Check the combined EVA carriage. Optional original machine meshes in --assembly."""
import argparse
from itertools import combinations
from pathlib import Path
import sys

import numpy as np
from shapely.geometry import LineString

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'parts/eva-fbs-9mm'))
from build import ORIGIN, REFERENCE, Manifold, arc, box, mesh, read, through_x, through_y

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from print_hold import export_held



def clear(label, a, b, tol=.001):
    overlap = (a ^ b).volume()
    if abs(overlap) > tol:
        raise ValueError(f'{label} overlap {overlap:.6f} mm3')


def route(loop):
    # Diagrammatic 0.63 mm belt backing from the machine. Split the closed
    # loop and turn each end into its own pocket. No teeth in this proxy.
    def ribbon(points):
        path = LineString(points).buffer(.315, cap_style=2, join_style=1)
        return through_y(list(path.exterior.coords)[:-1], -10.697316, -1.697316)
    left = [(-25, 39.9), (-22, 40.51)] + arc(-18.7, 38.55, 2.10, 90, 0, 18)
    left += arc(-14.5, 35.4, 2.1, 180, 270, 18) + [(11.7, 33.30)]
    right = [(25, 39.915), (22, 39.97), (21, 39.97), (20.46, 39.91),
             (19.8, 39.69), (18.8, 39.65), (2, 39.65)]
    return loop - box(-24, -12, 36, 24, 0, 42) + ribbon(left) + ribbon(right)


def check(out, assembly):
    names = ['backplate', 'panel-left', 'panel-right']
    parts = {n: read(out/f'assembled-{n}.stl') for n in names}
    for name, body in parts.items():
        m = mesh(read(out/f'kevin-fbs-9mm-{name}.stl', origin=0))
        on_bed = m.triangles[:, :, 2].max(axis=1) < .001
        bed = m.area_faces[on_bed].sum()
        if bed < 500 or abs(m.bounds[0, 2]) > .001 or abs(m.volume-body.volume()) > .1:
            raise ValueError(f'{name} print orientation or volume')
        print(f'{name}: one closed part, {m.volume:.1f} mm3, bed contact {bed:.1f} mm2')
    plate = parts['backplate']
    original = read(REFERENCE/'plate.stl')
    # Right opening in mounted coordinates. Only this local strip may grow
    # above the former belt band. Preserve the pocket and the cover screw tab.
    strip = box(14.59, -13.61, 49.49, 22.01, -8.94, 50.51)
    for label, region in [('duct', box(-23, -18, -1, 23, 1, 20.39)),
                          ('chain', box(-23, -18, 49.86, 23, 1, 67))]:
        # Check both directions so filling a port fails just like cutting it away.
        clear(label, plate-original, region-strip, .05)
        clear(label, original-plate, region, .05)
    print('FBS duct and upper mount match reference outside the belt band and right landing')
    landing = box(14.61, -13.59, 49.501, 21.99, -9.46, 50.499)
    cover = parts['panel-right']
    relief = box(20.81, -13.59, 50.501, 21.99, -9.46, 50.799)
    lip = box(20.81, -11.5, 50.801, 21.99, -9.5, 51.0)
    if (landing-plate).volume() > .001 or (lip-cover).volume() > .001:
        raise ValueError('Missing 1.00 mm landing or right cover lip')
    clear('right cover relief', plate + cover, relief)
    clear('full grabber opening', plate, box(14.61, -11.899, 35.901, 22.01, -1.401, 49.499))
    print('1.00 mm bridge landing, 0.30 mm cover relief and 13.60 x 10.50 mm mouth checked')
    for x in (-18, 18):
        for z, seat in [(16.5, 3), (59.5, 3.5)]:
            head = Manifold.cylinder(3, 2.75, 2.75, 64).rotate([90, 0, 0])
            clear('M3 head seat', plate, head.translate([x, -seat, z]))
    clear('screw head', plate, through_x(-22, -18, 2.75))
    clear('screw shank', plate, through_x(-20, -13, 1.5))
    clear('belt return', plate, box(-23, -10.7, 26, 23, -1.7, 28.3))
    clear('grabber travel', plate, box(-13.99, -11.65, 36.2, 23, -1.65, 49.2))
    print('Four M3 seats, tension screw, 9 mm return and sliding grabber envelope clear')
    if assembly:
        def ref(n):
            return read(assembly/f'{n}.stl')
        grabber = ref('clamp').translate([-.00411159, -.16736765, -.005715])
        parts.update(grabber=grabber, nut=ref('nut').translate([0, -1.65, 0]),
                     screw=ref('bolt').translate([0, -1.65, 0]), belt=route(ref('x-belt-9mm')))
        export_held(mesh(parts['belt']).apply_translation(ORIGIN), out/'assembled-belt.stl')
        for neighbor in ['duct', 'blower', 'chain', 'brace', 'spacer', 'top']:
            external = ref(neighbor)
            for name in names:
                clear(f'{name} / {neighbor}', parts[name], external)
        print('Assembly exports checked against duct, blower, chain, brace, spacer and top')
    for a, b in combinations(parts, 2):
        if {a, b} == {'screw', 'nut'}:
            continue  # mating threads
        clear(f'{a} / {b}', parts[a], parts[b])
    print('PRINT HOLD. Pairwise geometry only (0.001 mm3 tolerance): ' + ', '.join(parts))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out', type=Path)
    parser.add_argument('--assembly', type=Path)
    args = parser.parse_args()
    check(args.out, args.assembly)
