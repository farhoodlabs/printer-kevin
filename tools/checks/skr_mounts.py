"""Check the four SKR 2 posts and their SolidCraft sample in STL coordinates.
Usage: skr_mounts.py rear-case-build [assembly-base.stl]
The optional assembly mesh uses the printer's XYZ axes and the cross piece at Y = -30.
"""
from pathlib import Path
import sys

import trimesh
from manifold3d import Manifold

if __package__:
    from .pi_mounts import cylinder, require_empty, solid, sweep
else:
    from pi_mounts import cylinder, require_empty, solid, sweep
from print_hold import NOTICE


def box(x, y, z, a, b, c):
    return Manifold.cube((a-x, b-y, c-z)).translate((x, y, z))


def load(path):
    mesh = trimesh.load(path)
    if mesh.body_count != 1:
        raise ValueError(f'Expected a single solid in {path}')
    return solid(mesh)


def check(folder, assembly=None):
    print(NOTICE)
    if assembly:
        base = load(assembly).transform([[0, -1, 0, -30], [1, 0, 0, 0], [0, 0, 1, 0]])
    else:
        base = load(folder/'kevin-rear-case-bottom.stl')
    sample = load(folder/'kevin-skr2-post-sample.stl')
    # Independent of the CAD dimensions. 101.85 x 76.30 pattern, 1.6 PCB, M3x8.
    def post(b, pos):
        def clear(part, what):
            require_empty(part ^ b, pos+' '+what)

        def filled(part, what):
            require_empty(part - b, pos+' '+what)

        # Slide from the cross piece on the floor, push to the flat stop,
        # then centre and pull up through the available 0.6 mm of travel.
        nut = box(-2.75, -2.75, 4, 2.75, 2.75, 5.8)
        # Start entirely outside the foot, within the wall on the cross-piece side.
        for path in sweep(nut, (-13, 0, 0), (.1, 0, 0), (0, 0, 0), (0, 0, .6)):
            clear(path, 'DIN 562 insertion and pickup')
        clear(box(-6.51, -3.49, 4.01, -6.3, 3.49, 6.39), 'flared entry')
        clear(box(-4.69, -2.99, 4.01, 2.84, 2.99, 6.39), '6 mm seat')
        filled(box(2.86, -2.9, 4.01, 4.9, 2.9, 6.39), 'flat stop')
        if (b ^ nut.rotate((0, 0, 45))).volume() < 1:
            raise ValueError(pos+' missing anti-rotation walls')
        for sign in (-1, 1):
            # The flare starts 4.7 mm towards the cross piece.
            cheek = box(-4.69, 3.01, 4.01, 4.9, 6.49, 7.79)
            filled(cheek if sign == 1 else cheek.mirror((0, 1, 0)), 'wide base')
            land = box(1.81, -2.75, 6.41, 2.74, 2.75, 7.79)
            filled(land if sign == 1 else land.mirror((1, 0, 0)), 'nut bearing land')
        clear(box(-1.79, -2.99, 6.39, 1.79, 2.99, 6.59), 'first roof step')
        clear(box(-1.79, -1.79, 6.59, 1.79, 1.79, 6.79), 'second roof step')
        filled(box(1.0, 1.91, 6.61, 1.75, 2.75, 6.79), 'cross bridge')
        clear(cylinder(0, 0, 1.501, 9.01, 1.694), 'bore')
        filled(cylinder(0, 0, 0.01, 1.499, 1.69), 'blind floor')
        filled(cylinder(0, 0, 8.21, 8.999, 3.39) -
               cylinder(0, 0, 8.2, 9.01, 1.71), 'raised washer')
        clear(cylinder(0, 0, 9.001, 10.6, 3.5), 'board height')
        clear(cylinder(0, 0, 2.6, 45, 1.5), 'screw shank')
        clear(cylinder(0, 0, 10.6, 45, 2.75), 'head access')
        print(pos+'  square nut path, stop, bridge, washer and M3x8 clear')

    for x in (28.7, 105):
        for y in (18.24, 120.09):
            post(base.translate((-x, -y, 0)), f'SKR 2 ({x:g}, {y:g})')
    post(sample.translate((-105, -120.09, 0)), 'Sample')
    section = base ^ box(84.3, 112, -1, 112.3, 128, 10)
    # SolidCraft facets the same curved surfaces differently on the small crop.
    # Require equal flat geometry and limit the difference on the round features.
    curves = cylinder(105, 120.09, 1.49, 9.01, 1.72) + cylinder(105, 120.09, 7.79, 9.01, 3.82)
    for difference in (section - sample, sample - section):
        require_empty(difference - curves, 'Sample differs outside the bore and washer')
        if abs(difference.volume()) > .05:
            raise ValueError('Sample differs from base by more than 0.05 mm³')
    print('Sample matches base. Model only. Check bridges, nut handling and board fit physically.')


if __name__ == '__main__':
    check(Path(sys.argv[1]), Path(sys.argv[2]) if len(sys.argv) > 2 else None)
