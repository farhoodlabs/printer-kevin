# GoPro 2-finger -> 1/4"-20 bolt adapter for a Logitech C920/C930e on the 3DO V-Minion arm.
# Print seat-down (Z=0 is the camera seat), fingers up. Hinge axis along X.
import sys, numpy as np, trimesh
from manifold3d import Manifold, CrossSection
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from print_hold import export_held

SEG=96
FW=2.9            # finger width; the arm's gaps measure 3.15
FC=3.025          # finger centre from mid; the arm's gap centres are 6.05 apart
R=7.0             # finger end radius; the arm's fingers are 14 wide
HOLE=5.4          # M5 pivot
FLOOR=7.7         # seat to bolt-head underside: a 1/2" bolt leaves 12.7-7.7 = 5.0 mm of stud
HEAD_AF=11.45; HEAD_H=4.4   # 1/4"-20 hex head is 7/16" (11.11) AF, 5/32" (4.0) tall
SHAFT=6.7
ROOF=3.0
BX,BY,BR=9.0,11.0,3.0
base_top=FLOOR+HEAD_H+ROOF
axis_z=base_top+8.0           # the arm's 7 mm finger ends clear the base by 1 mm
def rrect(hx,hy,r):
    return CrossSection.batch_hull([CrossSection.circle(r,SEG).translate([sx*(hx-r),sy*(hy-r)]) for sx in(-1,1) for sy in(-1,1)])
part=Manifold.extrude(rrect(BX,BY,BR),base_top)
prof=CrossSection.batch_hull([CrossSection.circle(R,SEG).translate([0,axis_z]),
      CrossSection.square([2*R,1.0]).translate([-R,base_top-0.5])])
prof=prof-CrossSection.circle(HOLE/2,SEG).translate([0,axis_z])
M=np.array([[0,0,1,0],[1,0,0,0],[0,1,0,0]],float)   # (u,v,w) -> (X=w, Y=u, Z=v)
for xc in(-FC,FC):
    part=part+Manifold.extrude(prof,FW).transform(M).translate([xc-FW/2,0,0])
# captured bolt: hex pocket plus shaft slot, both open to -Y; flats face +-X so the head can't turn
hexcs=CrossSection.circle(HEAD_AF/np.sqrt(3),6).rotate(30)
headcs=hexcs+CrossSection.square([HEAD_AF,BY+1]).translate([-HEAD_AF/2,-BY-1])
shaftcs=CrossSection.circle(SHAFT/2,SEG)+CrossSection.square([SHAFT,BY+1]).translate([-SHAFT/2,-BY-1])
part=part-Manifold.extrude(headcs,HEAD_H).translate([0,0,FLOOR])
part=part-Manifold.extrude(shaftcs,FLOOR+0.02).translate([0,0,-0.01])
m=part.to_mesh()
t=trimesh.Trimesh(m.vert_properties[:,:3],m.tri_verts)
print('watertight',t.is_watertight,'vol',round(t.volume,1),'bounds',t.bounds.round(2).tolist(),'axis_z',axis_z)
# hex orientation check: X extent of pocket should be the across-flats
export_held(t, sys.argv[1])
