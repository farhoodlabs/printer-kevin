"""Check the shortened UHP cap and surface-mounted inlet panel, in the part-local frame.
Usage: psu_back_cover.py BUILD
Nominal geometry only. The physical inlet and connected wires are not present.
"""
import argparse
from pathlib import Path

import numpy as np
import trimesh
from manifold3d import Manifold
from shapely import Polygon, union_all
if __package__:
    from .psu_nuts import box, cyl_y, empty, load, X_BOLT, END_Z
else:
    from psu_nuts import box, cyl_y, empty, load, X_BOLT, END_Z


def rounded(width, height, radius, y0, y1):
    # Independent rounded rectangular gauge centred on the inlet.
    return Manifold.batch_hull([
        cyl_y(-98.1 + i*(width/2-radius), 33.1 + j*(height/2-radius), y0, y1, radius)
        for i in (-1, 1) for j in (-1, 1)])


def landing(mesh, direction):
    """Area on the common XZ mating plane in the assembled STL."""
    flat = (mesh.face_normals[:, 1] * direction > .99999)
    on_plane = np.max(abs(mesh.triangles[:, :, 1] + 177.4), axis=1) < .001
    return union_all([Polygon(t[:, [0, 2]]) for t in mesh.triangles[flat & on_plane]])


def check(build):
    # In build orientation the entire seat must start at the bed. A shelf can
    # connect to the side walls and pass the isolated-start test with no material below.
    part = trimesh.load(build/'kevin-psu-rear-cap.stl')
    down = part.face_normals[:, 2] < -np.sqrt(.5) - 1e-4
    z = part.triangles_center[:, 2]
    early = part.area_faces[down & (z > .001) & (z < 6.49)].sum()
    bed = part.area_faces[down & (z < .001)].sum()
    print(f'Rear seat on bed {bed:.2f} mm². Downward area steeper than a 45° overhang below insert roofs {early:.3f} mm².')
    if early > .001 or bed < 1000 or not np.isclose(part.extents[2], 71.4, atol=.001):
        raise ValueError('Rear shell must print directly on the IEC seat without a suspended ledge')
    shell_face = landing(trimesh.load(build/'assembled-rear-cap.stl'), -1)
    panel_face = landing(trimesh.load(build/'assembled-iec-panel.stl'), 1)
    contact = shell_face.intersection(panel_face).area
    if contact < 640:
        raise ValueError('Insufficient contact on the flat panel seat')
    print(f'Shell and panel contact at Y -177.4 mm over {contact:.2f} mm².')
    cap = load(build/'assembled-rear-cap.stl')
    panel = load(build/'assembled-iec-panel.stl')
    arm = load(build/'assembled-bracket-rear.stl')
    supply = load(build/'ref-psu.stl')
    for body, bounds in [(cap, [-124.4, -177.4, -1, -67.2, -106, 67.2]),
                         (panel, [-117.1, -181, 1.1, -79.1, -177.4, 65.1])]:
        if not np.allclose(body.bounding_box(), bounds, atol=.001):
            raise ValueError('Unexpected rear envelope')
        empty('PSU', body ^ supply)
        empty('rear arm', body ^ arm)
    # Verify that the full outer edge returns to within 0.8 mm of the PSU.
    # This catches the gap through the former bevel even if the overall box is right.
    empty('rear return', box(-119.38, -110.99, 1.61, -108.81, -106.01, 64.59) - cap)
    empty('ramp root', box(-120.65, -117.9, 7.5, -115.8, -111.1, 58.7) - cap)
    empty('side slip clearance', cap ^ box(-108.79, -111, 2.1, -108, -106, 64.1))
    print('Closed 5 mm return. 0.8 mm nominal side gap to PSU.')
    # Axial removal. The through opening is constant through the 1 mm lip.
    for distance in (0, .2, .5, 1, 2, 3, 3.6, 5, 25, 55):
        empty('panel withdrawal', cap ^ panel.translate([0, -distance, 0]))
    empty('27.9 x 47.2 aperture', panel ^ rounded(27.86, 47.16, 1.99, -182, -176))
    land = rounded(30.1, 49.4, 3.1, -180.99, -180.01) - rounded(27.95, 47.25, 2.02, -182, -178)
    empty('missing snap lip', land - panel)
    # Clips lie on the straight sides. Check 2.3 mm extra per side over the
    # central 42 mm and the full cutout profile through to the PSU separately.
    clip = box(-114.35, -179.98, 12.1, -81.85, -163, 54.1)
    empty('latch clearance', panel ^ clip)
    empty('latch clearance behind panel', cap ^ clip)
    empty('rear passage', cap ^ rounded(27.9, 47.2, 2, -182, -129.01))
    print('Surface-mounted IEC panel. 1.0 mm snap lip, R2 corners, clip relief and withdrawal checked.')
    for x, z in [(-110.4, 4.65), (-85.8, 61.55)]:
        empty('M3 button head', panel ^ cyl_y(x, z, -182, -179.21, 2.85))
        empty('M3 shank', panel ^ cyl_y(x, z, -181, -177, 1.5))
        empty('insert bore', cap ^ cyl_y(x, z, -178, -170.91, 2.09))
        annulus = cyl_y(x, z, -177.39, -170.91, 3.55) - cyl_y(x, z, -178, -170, 2.11)
        empty('insert support', annulus - cap)
        empty('screw approach', cap ^ cyl_y(x, z, -240, -177.41, 2.85))
    for z in END_Z:
        empty('cap screw access beside panel', panel ^ cyl_y(X_BOLT, z, -250, -137, 2.75))
    print('Two recessed M3 buttons, two 4.2 x 6.5 mm insert pilots. Check actual insert fit and screw reach.')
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
