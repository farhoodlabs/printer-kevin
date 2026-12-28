"""Check the UHP shell and full-width removable rear face in the part-local frame.
Usage: psu_back_cover.py BUILD
Nominal geometry only. The physical inlet and connected wires are not present.
"""
import argparse
from pathlib import Path

import numpy as np
import trimesh
from manifold3d import Manifold
from shapely import Polygon, box as rectangle, union_all
if __package__:
    from .psu_nuts import box, cyl_y, empty, load, X_BOLT, END_Z
else:
    from psu_nuts import box, cyl_y, empty, load, X_BOLT, END_Z


def rounded(width, height, radius, y0, y1):
    # Independent rounded rectangular gauge centred on the inlet.
    return Manifold.batch_hull([
        cyl_y(-95.8 + i*(width/2-radius), 33.1 + j*(height/2-radius), y0, y1, radius)
        for i in (-1, 1) for j in (-1, 1)])


def landing(mesh, direction):
    """Area on the common XZ mating plane in the assembled STL."""
    flat = (mesh.face_normals[:, 1] * direction > .99999)
    on_plane = np.max(abs(mesh.triangles[:, :, 1] + 177), axis=1) < .001
    return union_all([Polygon(t[:, [0, 2]]) for t in mesh.triangles[flat & on_plane]])


def bridge_roofs(part):
    """Only the two bounded channels can bridge before the insert roofs."""
    down = part.face_normals[:, 2] < -np.sqrt(.5) - 1e-4
    z = part.triangles_center[:, 2]
    early = down & (z > .001) & (z < 6.399)
    roof = early & (np.max(abs(part.triangles[:, :, 2] - 2.6), axis=1) < .001)
    # The print transform reverses Z, putting the long lip at print Y=4.5.
    target = union_all([rectangle(11.45, 3.35, 45.75, 5.65),
                        rectangle(17.45, 62.55, 39.75, 64.85)])
    found = union_all([Polygon(t[:, :2]) for t in part.triangles[roof]])
    extra = part.area_faces[early & ~roof].sum()
    if extra > .001 or found.symmetric_difference(target).area > .002:
        raise ValueError('Unexpected unsupported area or missing two-sided bridge at the IEC seat')
    return found.area


def check(build):
    # In build orientation the entire seat must start at the bed. A shelf can
    # connect to the side walls and pass the isolated-start test with no material below.
    part = trimesh.load(build/'kevin-psu-rear-cap.stl')
    down = part.face_normals[:, 2] < -np.sqrt(.5) - 1e-4
    z = part.triangles_center[:, 2]
    bed = part.area_faces[down & (z < .001)].sum()
    if bed < 1900 or not np.isclose(part.extents[2], 71, atol=.001):
        raise ValueError('Rear shell must print directly on the IEC seat without a suspended ledge')
    print(f'Rear seat on bed {bed:.2f} mm². Two 2.3 mm spans, roof area {bridge_roofs(part):.2f} mm².')
    shell_face = landing(trimesh.load(build/'assembled-rear-cap.stl'), -1)
    panel_face = landing(trimesh.load(build/'assembled-iec-panel.stl'), 1)
    # Check the actual exterior loops, including all four corners. A small proud
    # bezel can have good contact and still leave most of the end face exposed.
    perimeter = Polygon([(-122.4, -1), (-72.2, -1), (-70.2, 1), (-70.2, 65.2),
                         (-72.2, 67.2), (-122.4, 67.2), (-127.4, 62.2), (-127.4, 4)])
    perimeter = perimeter.buffer(-.4, join_style='mitre')
    for face in (shell_face, panel_face):
        if face.geom_type != 'Polygon' or Polygon(face.exterior).symmetric_difference(perimeter).area > .002:
            raise ValueError('Rear shell and IEC face must share the entire faceted perimeter')
    contact = shell_face.intersection(panel_face).area
    if contact < 1880:
        raise ValueError('Insufficient contact on the flat panel seat')
    print(f'Full perimeter matches at Y -177 mm. Shell and panel contact over {contact:.2f} mm².')
    face_print = trimesh.load(build/'kevin-psu-iec-panel.stl')
    z = face_print.triangles_center[:, 2]
    down = face_print.face_normals[:, 2] < -np.sqrt(.5) - 1e-4
    # Only the two button counterbores may bridge. The interior lip starts on the bed.
    for x in (8.1, 49.1):
        dist = np.linalg.norm(face_print.triangles[:, :, :2] - [x, 34.1], axis=2)
        down &= ~((dist.max(axis=1) < 3.151) & (z >= 1.799) & (z < 2.201))
    if face_print.area_faces[down & (z > .001)].sum() > .001:
        raise ValueError('Unsupported area on the IEC face outside the button seats')
    cap = load(build/'assembled-rear-cap.stl')
    panel = load(build/'assembled-iec-panel.stl')
    arm = load(build/'assembled-bracket-rear.stl')
    supply = load(build/'ref-psu.stl')
    for body, bounds in [(cap, [-124.4, -177, -1, -67.2, -106, 67.2]),
                         (panel, [-124.4, -181, -1, -67.2, -175, 67.2])]:
        if not np.allclose(body.bounding_box(), bounds, atol=.001):
            raise ValueError('Unexpected rear envelope')
        empty('PSU', body ^ supply)
        empty('rear arm', body ^ arm)
    # A recess alone can reproduce the correct roof but have no wall on one side.
    for z, half in [(62.7, 17), (3.5, 11)]:
        a, b = -95.8 - half, -95.8 + half
        for dz in [-2., 2.]:
            support = box(a-.14, -176.99, z+dz-.84, b+.14, -174.39, z+dz+.84)
            empty('continuous bridge landing', support - cap)
        empty('channel depth', cap ^ box(a-.14, -177.01, z-1.14, b+.14, -174.41, z+1.14))
        empty('lip core', box(a+.31, -177.01, z-.99, b-.31, -175.41, z+.99) - panel)
        empty('lip tip', box(a+.8, -175.41, z-.59, b-.8, -175.01, z+.59) - panel)
        empty('sag allowance', panel ^ box(a-.15, -174.99, z-1.15, b+.15, -174.41, z+1.15))
    for dx, dz in ((.149, 0), (-.149, 0), (0, .149), (0, -.149)):
        empty('lip slide clearance', cap ^ panel.translate([dx, 0, dz]))
        if (cap ^ panel.translate([dx*1.2, 0, dz*1.2])).volume() < .01:
            raise ValueError('Locating lip failed to arrest lateral movement')
    print('Both walls support each roof. Lips engage 2 mm with 0.15 mm per side and 0.6 mm roof clearance.')
    # Verify that the full outer edge returns to within 0.8 mm of the PSU.
    # This catches the gap through the former bevel even if the overall box is right.
    empty('rear return', box(-119.38, -110.99, 1.61, -108.81, -106.01, 64.59) - cap)
    empty('ramp root', box(-120.65, -117.9, 7.5, -115.8, -111.1, 58.7) - cap)
    empty('side slip clearance', cap ^ box(-108.79, -111, 2.1, -108, -106, 64.1))
    print('Closed 5 mm return. 0.8 mm nominal side gap to PSU.')
    # Axial removal. The through opening is constant through the 1 mm lip.
    for distance in (0, .2, .5, 1, 2, 3, 4, 5, 25, 55):
        empty('panel withdrawal', cap ^ panel.translate([0, -distance, 0]))
    empty('27.9 x 47.2 aperture', panel ^ rounded(27.86, 47.16, 1.99, -182, -176))
    land = rounded(30.1, 49.4, 3.1, -180.99, -180.01) - rounded(27.95, 47.25, 2.02, -182, -178)
    empty('missing snap lip', land - panel)
    # Clips lie on the straight sides. Check 2.3 mm extra per side over the
    # central 42 mm and the full cutout profile through to the PSU separately.
    clip = box(-112.05, -179.98, 12.1, -79.55, -163, 54.1)
    empty('latch clearance', panel ^ clip)
    empty('latch clearance behind panel', cap ^ clip)
    empty('rear passage', cap ^ rounded(27.9, 47.2, 2, -182, -129.01))
    print('Full IEC face. 1.0 mm snap lip, R2 corners, clip relief and withdrawal checked.')
    flange = rounded(30.5, 50, 3.5, -184, -181.001)
    for x, z in [(-116.3, 33.1), (-75.3, 33.1)]:
        empty('reference inlet flange vs driver', flange ^ cyl_y(x, z, -240, -179.21, 3.15))
        empty('M3 button head', panel ^ cyl_y(x, z, -182, -179.21, 2.85))
        empty('M3 shank', panel ^ cyl_y(x, z, -181, -177, 1.5))
        empty('insert bore', cap ^ cyl_y(x, z, -178, -170.61, 2.09))
        empty('pilot roof', cyl_y(x, z, -170.59, -169.01, 2.09) - cap)
        annulus = cyl_y(x, z, -176.99, -170.61, 3.55) - cyl_y(x, z, -178, -170, 2.11)
        empty('insert support', annulus - cap)
        empty('screw approach', cap ^ cyl_y(x, z, -240, -177.01, 2.85))
        for side in (-1, 1):
            edge = x + side * 2.25
            empty('button bearing land', box(edge-.35, -179.19, z-.9, edge+.35, -177.01, z+.9) - panel)
    for z in END_Z:
        empty('cap screw access after face removal', cap ^ cyl_y(X_BOLT, z, -250, -137.01, 2.75))
        empty('covered cap bolt', cyl_y(X_BOLT, z, -177.5, -177.01, 2.75) - panel)
    print('Two recessed M3 buttons on 41 mm centres. Ø4.2 x 6.4 mm pilots, 5.8 mm reach. Face off first.')
    # Adam Tech IEC-GS-1-100 Rev C. Measure from the fixed face, excluding the rocker.
    depth = supply.bounding_box()[1] - (panel.bounding_box()[1] - 3)
    if depth < 53:
        raise ValueError('Insufficient space for the specified 53 mm wired depth')
    print(f'{depth:.1f} mm face to supply, {depth-30.5:.1f} mm past bare tabs, '
          f'{depth-53:.1f} mm beyond the 53 mm wired depth.')
    print('HOLD. Confirm printed seat, clip retention, bearing, insulation and connected inlet removal.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('build', type=Path)
    check(parser.parse_args().build)
