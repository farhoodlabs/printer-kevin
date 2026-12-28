"""Check the M3 fastener paths and 24 V entry in the exported front base. Nominal hardware only.
Usage: pi_mounts.py front-case-build [other-base.stl]
"""
import math
import pickle
import sys
from pathlib import Path

import trimesh
from manifold3d import CrossSection, Manifold as Solid, Mesh

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from print_hold import NOTICE, PARTS


def solid(mesh):
    body = Solid(Mesh(vert_properties=mesh.vertices.astype('f'), tri_verts=mesh.faces.astype('I')))
    if body.is_empty() or not mesh.is_volume:
        raise ValueError('Expected a closed, positive volume')
    return body


def cylinder(x, y, z, end, radius):
    return Solid.cylinder(end-z, radius, radius, 64).translate((x, y, z))


def sweep(part, *points):
    # Each envelope is convex. A hull covers the whole translation between endpoints.
    for start, end in zip(points, points[1:]):
        yield Solid.batch_hull([part.translate(start), part.translate(end)])


def front_feed(ref):
    """Two Ø4.5 mm test leads from the floor entry over the tie. No terminals or tie strap."""
    x0, x1, y0, y1 = ref['POWER']
    x, y = (x0+x1)/2, (y0+y1)/2
    _, tie_y = ref['POWER_TIE']
    # A trial 9 mm centreline bend, independent of the eventual wire specification.
    bend = 9
    wire = Solid.sphere(2.25, 32)
    arc = [(0, y-bend*(1-math.cos(a)), 4+bend*math.sin(a))
           for a in (math.radians(i) for i in range(0, 91, 5))]
    lead = sum(sweep(wire, (0, y, -14), *arc, (0, tie_y-4, 4+bend)), Solid())
    return lead.translate((x-2.5, 0, 0)) + lead.translate((x+2.5, 0, 0))


def require_empty(body, message):
    if abs(body.volume()) > 1e-4:
        raise ValueError(f'{message}: {body.volume():.5f} mm³')


def match_split_seat(base, x, y, angle, floor, *, face=4.5):
    """Compare the pocket to the actual rear split-post sample in its own local axes."""
    reference = solid(trimesh.load(PARTS/'rear-case/kevin-rear-lid-nut-sample.stl'))
    reference = reference.translate((-120, -128, -2)).rotate((0, 0, 90))
    seat = base.translate((-x, -y, -floor)).rotate((0, 0, -angle))
    # The reference face is 3.4 mm from the axis. The straight entry extends
    # to 4.5 mm at the lid blocks and 6.5 mm at the wider Pi feet.
    common = Solid.cube((6.99, 7.2, 2.798)).translate((-3.6, -3.6, .001))
    tag = f'Front seat {x:g}, {y:g}'
    for difference in (seat-reference, reference-seat):
        if abs((difference ^ common).volume()) > .002:
            raise ValueError(tag+' differs from split-post slot or bridge steps')
    mouth = Solid.cube((face - 3.4, 6.68, 2.38)).translate((3.4, -3.34, .01))
    require_empty(seat ^ mouth, tag+' entry obstruction')
    require_empty(Solid.cube((face + 3.3, 5.48, .15)).translate((-3.31, -2.74, -.16))
                  - cylinder(0, 0, -.2, .1, 1.73) - seat, tag+' unsupported slot floor')


def check_foot(base, x, y, label):
    local = base.translate((-x, -y, 0))
    outline = CrossSection([[(-5, -6.5), (5, -6.5), (6.5, -5), (6.5, 5),
                             (5, 6.5), (-5, 6.5), (-6.5, 5), (-6.5, -5)]])
    # Flat foot, chamfers and the full 1.3 mm roof above the nut. The rear
    # edge of the foot at X19.1 Y91 blends into the lower screen support.
    window = CrossSection.square((13.2, 13.2), center=True)
    if (x, y) == (19.1, 91):
        window -= CrossSection.square((11, 2)).translate((-6.6, 5.49))
    for z in (4.1, 10.5, 14.29):
        expected = outline if z < 7.3 else outline - CrossSection.circle(1.7, 96)
        section = local.slice(z)
        if ((expected - section).area() + ((section - expected) ^ window).area()) > .08:
            raise ValueError(label+' foot width, bevel or bearing face')
    # 0.4 mm 45 degree transition, then a Ø6.8 mm annular land at Z17.3.
    for z, radius in ((14.32, 3.78), (14.68, 3.42), (14.72, 3.4), (17.29, 3.4)):
        outer = CrossSection.circle(radius, 96)
        annulus = outer - CrossSection.circle(1.7, 96)
        section = local.slice(z) ^ CrossSection.circle(4, 96)
        if (annulus - section).area() + (section - annulus).area() > .12:
            raise ValueError(label+' washer root or ring')
    require_empty(cylinder(0, 0, 17.301, 18.9, 3.4) ^ local, label+' board height')


def check_screen_mounts(base, ref):
    # Use the screen's tilted coordinates. The left lower block is joined
    # to the Pi foot, so check the entire insertion path through the side.
    for x, z in ref['SC_BEZEL']:
        upper = z > 0
        depth = ref['SC_NUT_UP' if upper else 'SC_NUT_LO'][0] + .05
        nut = Solid.cylinder(2.4, 5.5 / math.sqrt(3), 5.5 / math.sqrt(3), 6)
        nut = nut.rotate((0, 0, 90 if upper else 0)).rotate((-90, 0, 0)).translate((x, depth, z))
        start = (0, 0, 13) if upper else (-math.copysign(12.5, x), 0, 0)
        path = next(sweep(nut, start, (0, 0, 0)))
        shank = Solid.cylinder(29 if upper else 24, 1.5, 1.5, 32)
        shank = shank.rotate((-90, 0, 0)).translate((x, -13.2, z))
        for tool in (path, shank):
            require_empty(base ^ tool.transform(ref['MC']), f'Screen hardware at {x}, {z}')


def check(directory, path):
    print(NOTICE)
    mesh = trimesh.load(path)
    if mesh.body_count != 1:
        raise ValueError('Expected a single base')
    base = solid(mesh)
    with (directory/'ref.pkl').open('rb') as f:
        ref = pickle.load(f)
    parts = ref['parts']
    check_screen_mounts(base, ref)
    print('All four tilted screen nut paths and screw shanks clear')
    # The manual-power version has a continuous 4 mm floor under the former relay.
    for x in (62.5, 107.5):
        for y in (14, 34):
            footprint = (x-4.99, y-4.99)
            floor = Solid.cube((9.98, 9.98, 4)).translate((*footprint, 0))
            above = Solid.cube((9.98, 9.98, 6)).translate((*footprint, 4))
            require_empty(floor - base, f'Floor void at {x}, {y}')
            require_empty(above ^ base, f'Obsolete post at {x}, {y}')
    print('Continuous 4 mm floor at all four former relay mounts')
    assembly = base
    origin = (0, 0, 0)
    for part in parts.values():
        body = solid(part)
        for step in sweep(body, (9, 0, 70), (9, 0, 12), (0, 0, 12), origin):
            require_empty(step ^ assembly, 'Board insertion')
    for part in parts.values():
        assembly += solid(part)
    lid = solid(trimesh.load(directory/'assembled-top.stl'))
    feed = front_feed(ref)
    if len(feed.decompose()) != 2:
        raise ValueError('Expected two separate continuous leads')
    require_empty(feed ^ assembly, '24 V pair against base or Pi')
    require_empty(feed ^ lid, '24 V pair against lid')
    print('24 V floor entry to tie-down clear with two Ø4.5 mm gauges and a trial 9 mm bend')

    for x, y in ((19.1, 42), (77.1, 42), (19.1, 91), (77.1, 91)):
        label = f'Pi ({x:g}, {y:g})'
        # Inner and outer gauges bound the nominal 3.4 mm bore including mesh chord error.
        require_empty(cylinder(x, y, 7.301, 17.31, 1.695) ^ base, label+' bore')
        for low, high in ((7.31, 10.59), (13.41, 17.299)):
            ring = cylinder(x, y, low, high, 2.98) - cylinder(x, y, low, high, 1.71)
            require_empty(ring - base, label+' annular support')
        check_foot(base, x, y, label)

        # The tested rear slot is flat from the mouth to the stop.
        nut = Solid.cube((5.5, 5.5, 1.8)).translate((x-2.75, y-2.75, 10.6))
        offset = (-11, 0, 0) if (x, y) == (77.1, 42) else (0, -11, 0)
        angle = 180 if offset[0] else -90
        match_split_seat(base, x, y, angle, 10.6, face=6.5)
        if (x, y) == (19.1, 91):
            # Come in beside the upper screen support, then translate underneath it.
            approach = [(9, -12, 70), (9, -12, 0), (0, -12, 0), origin]
            screw_path = approach
        else:
            approach = [(*offset[:2], 70), offset, origin]
            screw_path = [(0, 0, 70), origin]
        for step in sweep(nut, *approach, (0, 0, .6)):
            require_empty(step ^ base, label+' square nut path')

        # M3x10 with 5.5 x 3 head, staged at Z30 and seated at board top Z18.9.
        for part in (cylinder(x, y, 20, 30, 1.5), cylinder(x, y, 30, 33, 2.75)):
            for step in sweep(part, *screw_path, (0, 0, -11.1)):
                require_empty(step ^ assembly, label+' screw insertion')
            require_empty(part.translate((0, 0, -11.1)) ^ lid, label+' lid clearance')
        require_empty(cylinder(x, y, 21.9, 100, 1.5) ^ assembly, label+' slim key')
        print(f'{label}  13 mm bevelled foot, Ø6.8 ring, Ø3.4 bore, nut, screw and key paths clear')
    print('All four Pi seats match the rear split-post nut cavity and both roof steps.')
    print('Model only. Actual holes, bridge sag, hardware tolerances and hand access unverified.')


if __name__ == '__main__':
    folder = Path(sys.argv[1])
    check(folder, Path(sys.argv[2]) if len(sys.argv)>2 else folder/'kevin-front-case-bottom.stl')
