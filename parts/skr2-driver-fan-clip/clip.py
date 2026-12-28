# kevin SKR 2: a clip that holds a 25 mm fan over the X and Y driver heatsinks (sockets 1 and 2) by a plain friction fit:
# two flat walls slide 5 mm down each heatsink's flat sides. No screws into the board or case. usage: clip.py <out-dir>
# Local frame: origin midway between the two heatsinks at heatsink-top height, X along the driver row, Y toward the
# board centre/top edge (symmetric), Z up. Heatsinks (owner, 2026-12-25): 9 mm along X (fins run along X), 8.5 mm along Y
# (the fin stack), 11 mm tall. Socket pitch 21.7 mm (scaled from BTT's drawing, so X is left loose; the grip is on the Y faces).
import sys, numpy as np, trimesh
from manifold3d import Manifold, CrossSection
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from print_hold import export_held

SEG=96
PITCH=21.7; HX,HY=9.0/2,8.5/2
CX=(-PITCH/2,PITCH/2)
GAP_X=0.5            # clearance each X side (absorbs pitch error and the fin-end faces stay open for airflow)
GAP_Y=0.0            # friction fit: walls at the heatsink's 8.5 mm
WALL=1.2; RING_H=3.0 # ring between heatsink top (z=0) and plate underside
GRIP=5.0             # the walls reach 5 mm down the heatsink (owner, 2026-12-25)
FW=2*(HX+0.5+1.2)
PT=4.0               # plate thickness, z 3..7; fan sits on top
PXH,PYH,PR=17.7,14.0,3.0
OPEN_D=23.0; FAN_PITCH=20.0; M3_HOLE=3.4; M3_AF=5.8; M3_DEPTH=2.6   # M3 nut 5.5 AF x 2.4
def poly(pts):
    a=sum(pts[i][0]*pts[(i+1)%len(pts)][1]-pts[(i+1)%len(pts)][0]*pts[i][1] for i in range(len(pts)))
    return CrossSection([pts if a>0 else pts[::-1]])
def box(x0,y0,z0,x1,y1,z1): return Manifold.cube([x1-x0,y1-y0,z1-z0]).translate([x0,y0,z0])
def rr(hx,hy,r): return CrossSection.batch_hull([CrossSection.circle(r,SEG).translate([sx*(hx-r),sy*(hy-r)]) for sx in(-1,1) for sy in(-1,1)])
iy=HY+GAP_Y; oy=iy+WALL
# plate with fan opening; two bridges over the ring's Y walls so fingers and walls are carried along their full length
opening=CrossSection.circle(OPEN_D/2,SEG)
for sx in(-1,1):
    for sy in(-1,1):
        opening=opening-CrossSection.circle(M3_AF/np.sqrt(3)+1.0,48).translate([sx*FAN_PITCH/2,sy*FAN_PITCH/2])
pl=rr(PXH,PYH,PR)-opening
pl=pl+CrossSection.square([2*PXH,oy-iy+0.8]).translate([-PXH,iy-0.4])+CrossSection.square([2*PXH,oy-iy+0.8]).translate([-PXH,-oy-0.4])
part=Manifold.extrude(pl,PT).translate([0,0,RING_H])
for cx in CX:
    ix=HX+GAP_X; ox=ix+WALL
    ring=box(cx-ox,-oy,0,cx+ox,oy,RING_H)-box(cx-ix,-iy,-1,cx+ix,iy,RING_H+1)
    part=part+ring
    # corner stops resting on the heatsink top corners (triangles, legs 2 mm, 1 mm thick)
    for sx in(-1,1):
        for sy in(-1,1):
            tri=poly([[0,0],[-2.0*sx,0],[0,-2.0*sy]])
            part=part+Manifold.extrude(tri,1.0).translate([cx+sx*ix,sy*iy,0])
    # grip walls on the heatsink's two flat (+-Y) faces
    for sgn in(-1,1):
        part=part+box(cx-FW/2,iy if sgn>0 else -oy,-GRIP,cx+FW/2,oy if sgn>0 else -iy,0.01)
# fan screw holes and nut pockets (nuts on the underside)
cut=None
for sx in(-1,1):
    for sy in(-1,1):
        h=Manifold.cylinder(PT+2,M3_HOLE/2,M3_HOLE/2,32).translate([sx*FAN_PITCH/2,sy*FAN_PITCH/2,RING_H-1])
        n=Manifold.extrude(CrossSection.circle(M3_AF/np.sqrt(3),6),M3_DEPTH+0.01).translate([sx*FAN_PITCH/2,sy*FAN_PITCH/2,RING_H-0.01])
        cut=h+n if cut is None else cut+h+n
part=part-cut
m=part.to_mesh(); t=trimesh.Trimesh(m.vert_properties[:,:3],m.tri_verts,process=True)
print('watertight',t.is_watertight,'bodies',len(t.split(only_watertight=False)),'vol',round(t.volume,1),'bounds',t.bounds.round(2).tolist())
export_held(t, sys.argv[1]+'/fan-clip-use.stl')
p=t.copy(); p.apply_transform(trimesh.transformations.rotation_matrix(np.pi,[1,0,0])); p.apply_translation(-p.bounds[0]); export_held(p, sys.argv[1]+'/fan-clip-print.stl')
