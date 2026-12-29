"""Check the linked camera, fasteners and real housing meshes exported from Kevin.

Run with a folder of assembly-space STLs or use solidcraft_design.py --export.
All lengths are in mm. This check cannot establish the physical fit of a cable.
"""
from pathlib import Path
import sys

import numpy as np
import trimesh
from manifold3d import Manifold, Mesh

RAIL_OFFSET = np.array([-.032136873, .02409274758, 0.])
CAMERA_REFERENCES = ('panzer-body-x1', 'dj-spool-holder-front-mount',
                     'Body1', 'Body2', 'Body3', 'Body4')
PIVOT = np.array([113., 9., 0.])


def cover_in_print_pose(mesh):
    """Undo the installed 17° pose. Local X runs down, Y left and Z into the lens."""
    c, s = np.cos(np.radians(17)), np.sin(np.radians(17))
    origin = RAIL_OFFSET + PIVOT + [-9.75*c, -9.75*s, 153.35]
    axes = np.array([[0, 0, -1], [-s, c, 0], [c, s, 0]])
    mesh.vertices = (mesh.vertices - origin) @ axes.T + [41.25, 9.8, 0]
    return mesh


def tray_in_print_pose(mesh):
    """Return the unchanged embedded tray with the flat back on the bed."""
    c, s = np.cos(np.radians(17)), np.sin(np.radians(17))
    axes = np.array([[0, 0, -1], [s, -c, 0], [-c, -s, 0]])
    mesh.vertices = mesh.vertices @ axes.T
    mesh.apply_translation(-mesh.bounds[0])
    if (not mesh.is_volume or mesh.body_count != 1
            or not np.allclose(mesh.extents, [78.5, 13.2, 10.0], atol=.001)):
        raise ValueError('Unexpected OV5640 tray size or topology')
    return mesh


def check_cover(mesh):
    """Verify the blind mark and the orientation of the asymmetric artwork."""
    if not np.allclose(mesh.bounds, [[0, 0, 0], [82.5, 19.6, 13.85]], atol=.001):
        raise ValueError('Unexpected cover size or position')
    floor = np.all(np.abs(mesh.triangles[:, :, 2] - .4) < .0001, axis=1)
    area = mesh.area_faces[floor].sum()
    points = mesh.triangles[floor].reshape(-1, 3)
    if (abs(area - 75.97644) > .002 or
            not np.allclose(points.min(0), [55, 4.55, .4], atol=.001) or
            not np.allclose(points.max(0), [65.5, 15.05, .4], atol=.001)):
        raise ValueError('Unexpected Farhood Labs mark size, location or depth')
    # The bevel must narrow continuously into the lens bore without a flat roof.
    for z, width in ((.1, 14.1), (.8, 12.7), (1.4, 11.5), (2.4, 10.75)):
        section = mesh.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
        holes = [v[:, :2] for v in section.discrete if v[:, 0].min() > 34 and v[:, 0].max() < 51]
        if len(holes) != 1 or not np.allclose(np.ptp(holes[0], axis=0), width, atol=.012):
            raise ValueError(f'Unexpected lens bevel at Z{z}')
        if not np.allclose((holes[0].max(0) + holes[0].min(0)) / 2, [42.65, 9.8], atol=.01):
            raise ValueError('Lens centre moved')
    print('  Octagonal seat tapers into the 10.75 mm lens bore.')
    # Top plane and two asymmetric corners of the >_ knockout in SVG coordinates.
    for u, v in [(72.1, 15), (41.5, 112.8), (146.5, 178)]:
        expected = [60.25 + (v-120)*.05, 9.8 - (u-120)*.05, .4]
        if np.linalg.norm(points - expected, axis=1).min() > .001:
            raise ValueError('Cover mark missing or inverted')
    print('  One upright 10.5 mm Farhood Labs mark below lens, 0.4 mm recessed.')


def box(a, b):
    return Manifold.cube(np.subtract(b, a)).translate(a)


def cylinder(x, y, z, height, radius, along_y=False):
    tool = Manifold.cylinder(height, radius, radius, 96)
    if along_y:
        tool = tool.rotate([-90, 0, 0])
    return tool.translate([x, y, z])


def clear(label, one, other):
    overlap = (one ^ other).volume()
    if not np.isfinite(overlap) or abs(overlap) > .001:
        raise ValueError(f'{label} overlap {overlap:.4f} mm³')


def check_installed(folder):
    def load(name):
        mesh = trimesh.load(folder / (name + '.stl'))
        # The holder has three enclosed internal voids, each a separate shell.
        if not mesh.is_volume or (mesh.body_count != 1 and name != 'dj-spool-holder-front-mount'):
            raise ValueError(f'Unexpected solid in {name}')
        # Work in the local frame of the 3060, including for the holder and lid.
        mesh.apply_translation(-RAIL_OFFSET)
        solid = Manifold(Mesh(np.array(mesh.vertices, np.float32), np.array(mesh.faces, np.uint32)))
        if solid.is_empty():
            raise ValueError(f'{name} did not import')
        return solid

    bracket = load('riser-camera-mount')
    cover = load('panzer-cover-x1')
    tray, holder, lower, upper, bottom, top = map(load, CAMERA_REFERENCES)
    lid, screen = load('front-shell'), load('screen-plate')
    print('\n5. OV5640 mount and screw access, spool removed')
    check_cover(cover_in_print_pose(trimesh.load(folder / 'panzer-cover-x1.stl')))
    clear('Cover against tray', cover, tray)
    for bolt in (bottom, top):
        clear('Pivot screw against tray', bolt, tray)
        clear('Pivot screw against cover', bolt, cover)
    rail = box([115, -30, 0], [175, 0, 345])
    limits = [106.2, 0, 105.65, 141, 16.6, 201.05]
    if not np.allclose(bracket.bounding_box(), limits, atol=.002, rtol=0):
        raise ValueError('Unexpected installed mount or frame datum')
    clear('Rail seating', bracket, rail)
    clear('Corner plate', bracket, box([55, 0, 0], [145, 3, 90]))
    clear('Z cap', bracket, box([115, -40, 295], [182.4, 4.9, 367]))
    # Keep the two rail screws and two opposing pivot screws distinct, even if
    # another library part later receives one of these generated body names.
    for bolt, center in zip((lower, upper, bottom, top),
                            ([130, 1, 123.35], [130, 1, 183.35],
                             [113, 9, 112.15], [113, 9, 194.55])):
        if not np.allclose(np.mean(np.reshape(bolt.bounding_box(), (2, 3)), axis=0),
                           center, atol=.003, rtol=0):
            raise ValueError(f'Check fastener reference at {center}')
        clear('Fastener against mount', bolt, bracket)
    for z in (123.35, 183.35):
        # 4 mm seat, at least 3 mm of plastic beyond the bore at the seat.
        outer = cylinder(130, 0, z, 4, 6.25, True)
        bore = cylinder(130, -1, z, 6, 3.26, True)
        if ((outer - bore) - bracket).volume() > .001:
            raise ValueError(f'Insufficient M6 seat at Z{z}')
        access = cylinder(130, 4.001, z, 110, 5.05, True)
        for other in (bracket, cover, tray, holder, lid, screen):
            clear('Rail screw and driver', access, other)
    print('  Both M6 seats and Ø10.1 insertion paths clear with the housing fitted.')
    for z in (104.65, 197.05):
        clear('M3 head insertion', cylinder(113, 9, z, 5, 2.8), bracket)
    # Prevent the cable notch from becoming a closed hole on a future export.
    clear('Cable entry', box([118.56, -1, 105], [124.74, 10.59, 111.85]), bracket)
    clear('Cable roof', box([120.26, 10.59, 105], [123.04, 12.29, 111.85]), bracket)
    print('  Open 6.2 mm cable entry, 2.8 mm roof. Both M3 head gauges clear.')
    key = cylinder(113, 9, 55.65, 50, 1.55)
    print(f'  Lower pivot, 50 mm key against lid: {(key ^ lid).volume():.2f} mm³. '
          'Install pivots on bench first.')
    fixed = bracket + lower + upper + bottom + top
    for other in (holder, lid, screen):
        clear('Installed camera bracket', fixed, other)
    # A solid slab at the nearest spool flange is conservative at any spool height.
    spool = box([85, 21.2 - RAIL_OFFSET[1], 0], [285, 97.2, 345])
    # Conservative moving envelopes from the X limit, carried through all Z heights.
    extents = [(113.5, -72.8, -45.8), (109.3, -73.6, -23.5), (104.3, -46.3, -15.8),
               (97.5, -46.3, -11.3), (95.5, -16.3, -6.3), (94.2, -26.3, -3.3),
               (92.1, -11.3, -9.7), (51.5, -28.3, -2.3)]
    tool = sum((box([-200, low, 0], [right, high, 400]) for right, low, high in extents),
               Manifold())
    bed = box([-200, -200, 0], [77.5, 200, 98.2])
    nearby = {'spool': spool, 'holder': holder, 'toolhead': tool, 'bed': bed}
    gaps = {k: fixed.min_gap(s, 60.) for k, s in nearby.items()}
    for name, other in nearby.items():
        clear(name, fixed, other)
    if not np.allclose(np.array(cover.bounding_box())[[2, 5]], [112.1, 194.6], atol=.002):
        raise ValueError('Wrong housing height')
    gap = 60.
    for angle in range(26):
        for part in (cover, tray):
            h = part.translate(-PIVOT).rotate([0, 0, angle - 17]).translate(PIVOT)
            clear(f'Pivot {angle} degrees', h, fixed)
            clear(f'Riser {angle} degrees', h, rail)
            gap = min(gap, h.min_gap(bracket, 1.))
            for name, other in nearby.items():
                clear(name, h, other)
                gaps[name] = min(gaps[name], h.min_gap(other, 60.))
    if gap < .24:
        raise ValueError(f'Camera clearance only {gap:.3f} mm')
    print(f'  Camera 0–25° in 1° steps. Minimum bracket clearance {gap:.3f} mm.')
    print('  Minimum gaps in mm, ' + ', '.join(f'{name} {value:.2f}' for name, value in gaps.items()))
    print('  Connector, wire bends, inserts, T-nuts, optical field and real travel unverified.')


if __name__ == '__main__':
    check_installed(Path(sys.argv[1]))
