"""Build the reinforced UHP-350 mount in printer coordinates and print orientation.

Usage: python build.py OUT ratrig-y_idler.stl [--logo-svg LOCAL_F_MARK.svg] (requires solidcraft-cli)
X=-30 at the extrusion's PSU side, +Y forward, Z=0 at the idler bottom.
The default build is public. Only the local build cuts a mark in the standard face.
"""
import argparse
import pickle
from pathlib import Path
import numpy as np
import trimesh
from manifold3d import Manifold, Mesh
from shapely.geometry import Point, Polygon
from shapely.ops import unary_union
from brackets import brackets, caps, FRONT, REAR, SLOT_Z, XP, YFRONT, YREAR, ZP, M3_Z
from endcap import (box, cyl_x, cyl_y, prism_x, rear_panel, engraving,
                    FACE, LEFT, X_BOLT, END_Z, DEPTH)
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from print_hold import export_held


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('out', type=Path)
parser.add_argument('idler', type=Path)
parser.add_argument('--logo-svg', type=Path, help='Local Farhood Labs F-side monochrome SVG')
parser.add_argument('--solidcraft', action='store_true', help='Also write meshes placed in the Kevin STEP assembly')
args = parser.parse_args()
out = args.out
out.mkdir(parents=True, exist_ok=True)

it = trimesh.load(args.idler)
v = it.vertices
idler = trimesh.Trimesh(np.c_[-v[:, 0]-23.6, FACE-v[:, 2], 35.75-v[:, 1]], it.faces)
if not np.allclose(idler.bounds, [[-52.2, FACE-48, 0], [5, FACE, 66.5]], atol=.01):
    raise ValueError("Expected Rat Rig PP000044 y_idler in print orientation")
psu = box(XP-31, YREAR, ZP[0], XP, YFRONT, ZP[1])
cap, camera_cap = caps()
if args.logo_svg:
    plain = Manifold(Mesh(cap.vertices.astype('f'), cap.faces.astype('I')))
    cap = plain - engraving(args.logo_svg)

# Keep the original arm in its nominal drawing frame, then shift it to the STEP face.
IDLER_Y = (80., 128.)
ARM_X=(-95.2,-73.2)                  # across the cap's front face: as near the bed as the flat of that face goes
HINGE=(186.0,112.0)                  # pivot (Y, Z): 58 in front of the face and 14 above the bed's surface
ARM_FOOT=(34.0,60.0)                 # where it sits on the face (Z); the flat of the face ends at 61.5
ARM_SCREW_Z=(43.0,55.0)              # two M3 x 16 through its root into 2.8 mm holes in the cap
ARM_SEAT=4.0                         # plastic under each screw head
ARM_HOLE=12.5                        # depth of those holes
HEEL=50.0                            # as it prints, the hinge's round end leaves the bed at this angle and not at none
FR=7.0; FING=((-7.6,-4.6),(-1.45,1.45),(4.6,7.6)); PIVOT=5.4      # the hinge of parts/camera-arm: fingers 14 across, 3.15 gaps at 6.05, M5
TIE=(25.0,55.0)                      # two zip-tie slots through the arm, this far back from the pivot
CH=2.0

# ---------------- the camera's arm: a part of its own
# From the side it is one outline: the edge that faces forward and down runs straight from the foot on the cap to the hinge.
# It prints lying on that edge with the hinge's pin level. Nothing leans over the bed and nothing hangs: the foot and the
# upper edge face up, the screws' tunnels and the pin's hole are round holes, the fingers' gaps are upright slots.
hy,hz=HINGE; P_=np.array([hy,hz]); F0=np.array([IDLER_Y[1],ARM_FOOT[0]]); R0=np.array([IDLER_Y[1],ARM_FOOT[1]])
v=P_-F0; beta=np.arctan2(v[1],v[0])-np.arcsin(FR/np.linalg.norm(v))         # the lower edge: from the foot, touching the hinge's round end
e=np.array([np.cos(beta),np.sin(beta)]); nb=np.array([np.sin(beta),-np.cos(beta)])      # along that edge; out of it (down, as it prints)
h=np.radians(HEEL); Q=P_+FR*nb+(FR*np.sin(h)-FR*(1-np.cos(h))/np.tan(h))*e   # a heel under the round end: where its 50 degree tangent meets the edge
arm_p=unary_union([Polygon([tuple(F0),tuple(R0),tuple(Q)]),Point(hy,hz).buffer(FR,96)]).convex_hull
ax0,ax1=ARM_X; xm=(ax0+ax1)/2
arm=Manifold.batch_hull([prism_x(arm_p.buffer(-CH,join_style=2),ax0,ax1),prism_x(arm_p,ax0+CH,ax1-CH)])
d=P_-(F0+R0)/2; d=d/np.linalg.norm(d); n=np.array([d[1],-d[0]]); far=lambda a,b: tuple(P_+a*d+b*n)
cut=FR+1.6
gapp=Point(hy,hz).buffer(cut,48).union(Polygon([far(-cut,60),far(-cut,-60),far(60,-60),far(60,60)]))
for a,b in((ax0-3,xm+FING[0][0]),(xm+FING[0][1],xm+FING[1][0]),(xm+FING[1][1],xm+FING[2][0]),(xm+FING[2][1],ax1+3)): arm=arm-prism_x(gapp,a,b)
arm=arm-cyl_x(hy,hz,ax0-3,ax1+3,PIVOT/2)
up=-nb; rp=PIVOT/2; s45=np.sqrt(0.5)                             # the pin's hole lies level as it prints: a pointed top, not a round one that sags
arm=arm-prism_x(Polygon([tuple(P_+rp*s45*(e+up)),tuple(P_+rp*np.sqrt(2)*up),tuple(P_+rp*s45*(up-e))]),ax0-3,ax1+3)
for a in TIE:                        # 4 wide, 2 tall, with a pointed roof as it prints, so the roof is two 45 degree walls and not a bridge
    arm=arm-prism_x(Polygon([far(-a-2.0,1.0),far(-a+2.0,1.0),far(-a+2.0,-1.0),far(-a,-3.0),far(-a-2.0,-1.0)]),ax0-3,ax1+3)
for z in ARM_SCREW_Z:                # M3 from the front: a 3.4 hole, the head on a seat 4 from the cap, in a 6.2 tunnel out to the lower edge
    arm=arm-cyl_y(xm,z,IDLER_Y[1]-1,IDLER_Y[1]+ARM_SEAT+0.01,1.7)-cyl_y(xm,z,IDLER_Y[1]+ARM_SEAT,IDLER_Y[1]+60.0,3.1)

arm = arm.translate([0, FACE-IDLER_Y[1], 0])


def mesh(m):
    g = m.to_mesh()
    return trimesh.Trimesh(g.vert_properties[:, :3], g.tri_verts)


def export(name, body, rotation):
    t = body if isinstance(body, trimesh.Trimesh) else mesh(body)
    if not t.is_volume or t.body_count != 1 or not np.isclose(np.linalg.det(rotation), 1):
        raise ValueError(f'{name}: expected one closed, correctly oriented solid')
    export_held(t, out / f'assembled-{name}.stl')
    if args.solidcraft and name != 'nut-sample':
        # Keep the CAD placement separate from both the ideal extrusion frame
        # and the slicer orientation. The idler bottom defines assembly Z.
        placed = t.copy().apply_translation([-.032136873, 0, -.048833795])
        export_held(placed, out / f'placed-{name}.stl')
    q = trimesh.Trimesh(t.vertices @ np.transpose(rotation), t.faces)
    q.apply_translation(-q.bounds[0])
    if not q.is_volume or not np.isclose(t.volume, q.volume):
        raise ValueError(f'{name}: invalid print transform')
    export_held(q, out / f'kevin-psu-{name}.stl')
    print(f'{name:20s} {q.volume/1000:6.2f} cm³   print size {q.extents.round(3)} mm')


# Both one-piece noses print on the front face. The rear panel is flat.
front_down = [[1, 0, 0], [0, 0, 1], [0, -1, 0]]
rear_down = [[1, 0, 0], [0, 0, -1], [0, 1, 0]]
inside_down = [[0, -1, 0], [0, 0, 1], [-1, 0, 0]]
front, rear, sample = brackets()
export('bracket-front', front, rear_down)
export('bracket-rear', rear, front_down)
export('nut-sample', sample, rear_down)
export('front-cap', cap, front_down)
export('rear-panel', rear_panel(), inside_down)
export('front-cap-camera', camera_cap, front_down)
export('cap-camera-arm', arm, [[1, 0, 0], [0, np.cos(beta), np.sin(beta)], [0, -np.sin(beta), np.cos(beta)]])

export_held(idler, out / 'ref-idler.stl')
export_held(mesh(psu), out / 'ref-psu.stl')
with (out / 'ref.pkl').open('wb') as f:
    pickle.dump(dict(XP=XP, ZP=ZP, YS0=YREAR, YFRONT=YFRONT, M3_Z=M3_Z, SLOT_Z=SLOT_Z,
                     FRONT=FRONT, REAR=REAR, X_BOLT=X_BOLT, END_Z=END_Z, LEFT=LEFT,
                     HINGE=(hy+FACE-128, hz), xm=xm,
                     ARM_SCREW_Z=ARM_SCREW_Z, ARM_SEAT=ARM_SEAT, ARM_HOLE=ARM_HOLE,
                     FACE=FACE, ENGRAVING=DEPTH if args.logo_svg else 0), f)
