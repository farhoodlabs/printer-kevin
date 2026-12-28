"""Fit the unmodified stock IEC plate to Kevin's shorter one-piece rear cap.
Usage: psu_back_cover.py BUILD --iec "IEC support.stl"
Without the original plate, only the cap and nominal internal gauges are tested.
The inlet, connectors, wiring, insulation and electrical safety are outside this check.
"""
import argparse
from pathlib import Path

import numpy as np
import trimesh
from manifold3d import Manifold, Mesh
from psu_nuts import box, cyl_y, empty, load, X_BOLT, END_Z


def check(build, iec=None):
    cap = load(build/'assembled-rear-cap.stl')
    arm = load(build/'assembled-bracket-rear.stl')
    supply = load(build/'ref-psu.stl')
    bounds = cap.bounding_box()
    if not np.allclose(bounds, [-124.4, -179.6, -1, -67.2, -106, 67.2], atol=.001):
        raise ValueError('Unexpected rear envelope')
    empty('PSU', cap ^ supply)
    empty('rear arm', cap ^ arm)
    seat = bounds[1]
    gap = -129 - seat
    print(f'IEC seat Y{seat:.1f}. {gap:.1f} mm to PSU plane, {70.6-gap:.1f} mm shorter.')
    # The plate has a nominal 28 x 47 through opening. Check a central
    # 27.6 × 46.6 probe with the same two clipped lower corners. This is not an inlet model.
    gauge = Manifold.batch_hull([
        box(-111.9, seat-5, 15.1, -84.3, -129.01, 55.3),
        box(-106.6, seat-5, 9.8, -89.6, -129.01, 56.4),
        box(-110.8, seat-5, 15.1, -85.4, -129.01, 56.4)])
    empty('central passage through housing', gauge ^ cap)
    if iec:
        m = trimesh.load(iec)
        x, y, z = m.vertices.T
        m.vertices = np.c_[-65.5-y, 118.8+z, 32.85-x]
        plate = Manifold(Mesh(m.vertices.astype('f'), m.faces.astype('I')))
        if not m.is_volume or plate.is_empty() or not np.allclose(
                plate.bounding_box(), [-118.85,-184.5,-1,-77.05,-179.6,67.2], atol=.002):
            raise ValueError('Expected original IEC support in exploded source coordinates')
        empty('IEC plate vs housing', plate ^ cap)
        empty('IEC plate vs gauge', plate ^ gauge)
        for z in END_Z:
            empty('cap screw access beside IEC', plate ^ cyl_y(X_BOLT, z, -250, -137, 2.75))
        print('Unchanged IEC plate shifted 5 mm out and 20 mm forward. Cap screws accessible.')
    else:
        print('SKIP plate interference, screw passages and head paths. Supply --iec to check them.')
    for x in (-115.18226, -80.71685):
        for z in (2.80495, 63.39115):
            empty('insert pilot', cap ^ cyl_y(x, z, seat, seat+6.49, 2.09))
            annulus = cyl_y(x, z, seat+.01, seat+6.49, 3.55) - cyl_y(x,z,seat,seat+6.5,2.11)
            empty('insert wall', annulus - cap)
            if iec:
                empty('IEC screw passage', plate ^ cyl_y(x,z,-191,seat,1.5))
                empty('IEC head', plate ^ cyl_y(x,z,-191,seat-1.91,2.75))
    print('Four Ø4.2 × 6.5 mm insert seats with at least 1.45 mm radial wall checked.')
    print('HOLD. Inlet, boots, lead bend, slack for removal and actual insert fit unverified.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('build', type=Path)
    parser.add_argument('--iec', type=Path)
    args = parser.parse_args()
    check(args.build, args.iec)
