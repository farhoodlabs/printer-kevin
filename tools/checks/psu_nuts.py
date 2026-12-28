"""UHP-350 mounting hardware. Dimensions in the bracket frame, in mm.

Usage: psu_nuts.py BUILD [--supply DIR] [--assembly DIR] [--covers DIR]
Optional directories contain world-space STL exports from the working SolidCraft assembly.
"""
import argparse
from pathlib import Path
import sys

import trimesh
from manifold3d import Manifold, Mesh

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'parts/psu-mount'))
from brackets import CAD_TO_FRAME_X
from endcap import box, cyl_x, cyl_y, X_BOLT, END_Z

# Keep all independent joint probes in the original part-local CAD frame.
TO_LOCAL = (-CAD_TO_FRAME_X, 0, 0)
DATUM = (.032136873-CAD_TO_FRAME_X, 0, .048833795)
LEVELS = (9.9, 56.3)


def load(path, world=False):
    t = trimesh.load(path)
    if not t.is_volume:
        raise ValueError(f'Not a solid: {path}')
    m = Manifold(Mesh(vert_properties=t.vertices.astype('f'), tri_verts=t.faces.astype('I')))
    if m.is_empty():
        raise ValueError(f'Invalid mesh: {path}')
    return m.translate(DATUM if world else TO_LOCAL)


def empty(label, body):
    if abs(body.volume()) > .001:
        raise ValueError(f'{label}: {body.volume():.4f} mm³')


def hardware(y, z):
    # Head against the outside of the 2 mm flange. X -77..-75 is the bearing wall.
    nut = box(-75, y-2.75, z-2.75, -73.2, y+2.75, z+2.75)
    return nut, cyl_x(y, z, -79, -71, 1.5), cyl_x(y, z, -82, -79, 2.75)


def check_seat(body, y, z, sign):
    tag = f'M3 Y{y} Z{z}'
    nut, screw, head = hardware(y, z)
    # The entire translation along Y, with 0.6 mm play in X before tightening.
    path = Manifold.batch_hull([nut.translate((x, sign*d, 0))
                                for x in (0, .6) for d in (0, 12)])
    empty(tag+' square nut entry', path ^ body)
    empty(tag+' screw and head', (screw + head) ^ body)
    # Measure inwards from the screw axis, independently of the slot parameters.
    def gauge(x0, x1, d0, d1, half):
        lo, hi = sorted((y-sign*d0, y-sign*d1))
        return box(x0, lo, z-half, x1, hi, z+half)

    empty(tag+' pocket', gauge(-74.99, -72.61, -1.49, 2.84, 2.99) ^ body)
    empty(tag+' flare', gauge(-74.99, -72.22, -2.99, -2.91, 3.54) ^ body)
    empty(tag+' flat stop', gauge(-74.99, -72.61, 2.86, 3.35, 2.99) - body)
    empty(tag+' bearing wall', (gauge(-76.99, -75.01, -2.74, 2.74, 2.74)
                                - cyl_x(y, z, -78, -74, 1.71)) - body)
    empty(tag+' bore', cyl_x(y, z, -78, -69, 1.694) ^ body)
    turned = nut.translate((0, -y, -z)).rotate((45, 0, 0)).translate((0, y, z))
    if (turned ^ body).volume() < 1:
        raise ValueError(tag+' missing anti-rotation walls')


def check_cover(label, cover, bracket, y, sign):
    for z in LEVELS:
        nut, screw, head = hardware(y, z)
        gap = nut.min_gap(cover, 2)
        if gap < .249:
            raise ValueError(f'{label} Z{z}: seated nut gap {gap:.4f} mm')
        # Move each convex fastener backwards relative to the cover for a full stroke.
        for part in (nut, screw, head):
            sweep = Manifold.batch_hull([part, part.translate((0, -sign*80, 0))])
            empty(f'{label} Z{z} hardware during removal', sweep ^ cover)
        if (nut.translate((0, sign*2, 0)) ^ cover).volume() < .1:
            raise ValueError(f'{label} Z{z}: cover does not block outward slip')
        print(f'{label} Z{z}: {gap:.3f} mm nut gap, hardware sweep clear, 2 mm slip blocked')
    # Sample the two non-convex shells separately from the continuous fastener sweep.
    for distance in (0, .25, .5, 1, 2, 5, 10, 20, 35, 50, 80):
        empty(f'{label} at {distance} mm', cover.translate((0, sign*distance, 0)) ^ bracket)


def check_supply(folder):
    # One STL per occurrence. The one open terminal shell is bounded conservatively.
    parts = []
    fallback = 0
    for path in sorted(folder.glob('*.stl')):
        t = trimesh.load(path)
        if t.is_volume:
            parts.append(load(path, True))
        else:
            parts.append(box(*t.bounds[0], *t.bounds[1]).translate(DATUM))
            fallback += 1
    if len(parts) != 35:
        raise ValueError('Expected all 35 Mean Well occurrences')
    print(f'Supply: {len(parts)} bodies, {fallback} open mesh(es) bounded by boxes')
    for y in (88, -126):
        for z in LEVELS:
            _, screw, head = hardware(y, z)
            key = cyl_x(y, z, -130, -82, 1.45)
            approach = cyl_x(y, z, -130, -79, 2.75)
            contact = 0
            for part in parts:
                for probe in (screw, approach, key):
                    empty(f'Supply mounting path Y{y} Z{z}', part ^ probe)
                contact += (part ^ head.translate((.02, 0, 0))).volume() / .02
            if contact < 1:
                raise ValueError('Screw head misses supply flange')
            print(f'Y{y} Z{z}: M3x8 and driver clear, head contact about {contact:.2f} mm²')


def cap_seats(name, bracket, cap, end, sign):
    """Side-load thin nuts from the gap between the plates, before fitting the cover."""
    def y(depth):
        return end - sign*depth

    def span(a, b):
        return sorted((y(a), y(b)))

    for z in END_Z:
        tag = f'{name} cap Z{z:g}'
        x = X_BOLT
        a, b = span(4.8, 6.6)
        nut = box(x-2.75, a, z-2.75, x+2.75, b, z+2.75)
        # Approach from the open end with the nut 16 mm off-axis, then slide
        # across the gap. Test the entire 0.6 mm depth play in the channel.
        approach = Manifold.batch_hull([nut.translate((16, k*sign, 0)) for k in (0, 18)])
        slide = Manifold.batch_hull([nut.translate((dx, -sign*dy, 0))
                                    for dx in (0, 16) for dy in (0, .6)])
        empty(tag+' approach', approach ^ bracket)
        empty(tag+' slot', slide ^ bracket)
        empty(tag+' nut seating', nut ^ cap)
        stop = nut.translate((-.2, 0, 0))
        turned = nut.translate((-x, 0, -z)).rotate((0, 45, 0)).translate((x, 0, z))
        if (stop ^ bracket).volume() < .5 or (turned ^ bracket).volume() < .5:
            raise ValueError(tag+' stop or anti-rotation wall missing')
        if (nut.translate((2, 0, 0)) ^ cap).volume() < .5:
            raise ValueError(tag+' tab does not retain nut')
        # Continuous head path from outside, with the full nominal shank
        # through the cap. The nut is a solid gauge, tested independently.
        head_path = cyl_y(x, z, *span(-100, -8), 2.75)
        shank = cyl_y(x, z, *span(-8, 8), 1.5)
        for solid in (cap, bracket):
            empty(tag+' head path', head_path ^ solid)
            empty(tag+' M3x16', shank ^ solid)
        empty(tag+' shank clearance', cyl_y(x, z, *span(-8, 9.15), 1.68) ^ bracket)
        pilot_end = cyl_y(x, z, *span(9.22, 9.3), 1.69)
        empty(tag+' blind floor', pilot_end - bracket)
        bearing = cyl_y(x, z, *span(-8, -7.95), 2.75)
        area = (bearing ^ cap).volume()/.05
        if area < 5:
            raise ValueError(f'{tag} head bearing area {area:.2f}')
        print(f'{tag}: side insertion, stop, anti-rotation and keeper checked. '
              f'Head bearing {area:.2f} mm², 1.4 mm beyond seated nut, 1.2 mm to blind floor.')


def check(folder, assembly=None, covers=None):
    sample = load(folder/'assembled-nut-sample.stl')
    check_seat(sample, 88, 56.3, 1)
    for name, y, sign in (('front', 88, 1), ('rear', -126, -1)):
        bracket = (load(assembly/f'assembly-{name}.stl', True) if assembly
                   else load(folder/f'assembled-bracket-{name}.stl'))
        for z in LEVELS:
            check_seat(bracket, y, z, sign)
        if covers:
            filename = f'assembly-{name}-cap.stl'
            check_cover('SolidCraft '+name, load(covers/filename, True), bracket, y, sign)
        if name == 'front':
            crop = bracket ^ box(-78, 81, 50.5, -69, 92, 62.1)
            # Chordal approximation varies slightly on the CAD bore after cropping.
            for delta in (crop - sample, sample - crop):
                if abs(delta.volume()) > .05:
                    raise ValueError('Sample differs from front seat')
        cap = load(folder/f'assembled-{name}-cap.stl')
        check_cover(name+'-cap', cap, bracket, y, sign)
        cap_seats(name, bracket, cap, y+sign*3, sign)
    print('Four flat stops, 2 mm walls, DIN 562 paths and sample clear. PRINT HOLD.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('build', type=Path)
    parser.add_argument('--assembly', type=Path)
    parser.add_argument('--covers', type=Path)
    parser.add_argument('--supply', type=Path)
    args = parser.parse_args()
    check(args.build, args.assembly, args.covers)
    if args.supply:
        check_supply(args.supply)
