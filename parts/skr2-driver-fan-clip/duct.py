# kevin SKR 2: 2510 fan duct that friction-fits on the X and Y driver heatsinks and ducts all the fan's air into them.
# Local frame: origin midway between the heatsinks at heatsink-top height; X along the driver row; Z up.
# Heatsinks (owner, 2026-12-25): 9 along X (fins run along X), 8.5 along Y, 11 tall; socket pitch about 21.7.
import sys, numpy as np, trimesh
from manifold3d import Manifold, CrossSection
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from print_hold import export_held

SEG=96
PITCH=21.7; HX,HY=4.5,4.25; CX=(-PITCH/2,PITCH/2)
H=8.0                 # duct height, heatsink top to plate underside
PT=5.0                # plate, z H..H+PT; fan on top. Nut slots inside it: 1.2 skin under the fan, 2.6 slot, 1.2 floor
W=1.6                 # duct wall offset (about 1.2 normal to the sloped walls)
GRIP=5.0; GW=1.2      # friction walls on the flat Y faces, 5 mm down
LIP=0.25              # duct bottom sits on the outer fins' top edges
XPLAY=0.3             # duct bottom opening oversize per X side (socket pitch is scaled, not measured)
PXH,PYH,PR=17.7,14.0,3.0
OPEN_R=11.5; FAN_PITCH=20.0; M3_HOLE=3.4; M3_AF=5.8; M3_DEPTH=2.6
def box(x0,y0,z0,x1,y1,z1): return Manifold.cube([x1-x0,y1-y0,z1-z0]).translate([x0,y0,z0])
def rr(hx,hy,r): return CrossSection.batch_hull([CrossSection.circle(r,SEG).translate([sx*(hx-r),sy*(hy-r)]) for sx in(-1,1) for sy in(-1,1)])
def slab(cs,z,t=0.01): return Manifold.extrude(cs,t).translate([0,0,z])
def half(sign,r):     # half disc on the +X (sign=1) or -X side
    return CrossSection.circle(r,SEG)^CrossSection.square([r+1,2*r+2]).translate([0 if sign>0 else -r-1,-r-1])
inner=None; outer=None
for s,cx in zip((-1,1),CX):
    top_i=half(s,OPEN_R); bot_i=CrossSection.square([2*(HX+XPLAY),2*(HY-LIP)]).translate([cx-HX-XPLAY,-(HY-LIP)])
    i=Manifold.batch_hull([slab(top_i,H-0.01),slab(bot_i,0)])
    o=Manifold.batch_hull([slab(top_i.offset(W,join_type=None) if False else CrossSection.circle(OPEN_R+W,SEG)^CrossSection.square([OPEN_R+W+1,2*(OPEN_R+W)+2]).translate([-W if s>0 else -OPEN_R-1,-(OPEN_R+W)-1]),H-0.01),
                           slab(CrossSection.square([2*(HX+XPLAY+W),2*(HY-LIP+W)]).translate([cx-HX-XPLAY-W,-(HY-LIP+W)]),0)])
    i=i+box(cx-HX-XPLAY,-(HY-LIP),-0.5,cx+HX+XPLAY,HY-LIP,0.01)
    inner=i if inner is None else inner+i; outer=o if outer is None else outer+o
duct=outer-inner
# plate with the fan opening, notched round the four nut pockets
opening=CrossSection.circle(OPEN_R,SEG)
for sx in(-1,1):
    for sy in(-1,1): opening=opening-CrossSection.circle(M3_AF/np.sqrt(3)+1.0,48).translate([sx*FAN_PITCH/2,sy*FAN_PITCH/2])
plate=Manifold.extrude(rr(PXH,PYH,PR)-opening,PT).translate([0,0,H])
part=duct+plate
# friction walls on the heatsinks' flat Y faces
for cx in CX:
    for sy in(-1,1):
        y0,y1=(HY,HY+GW) if sy>0 else (-HY-GW,-HY)
        part=part+box(cx-HX-0.5-GW,y0,-GRIP,cx+HX+0.5+GW,y1,0.3)
part=part-inner   # keep the duct bore clear of the friction walls' tops
# M3: nuts slide into slots inside the plate from its +-Y edges, so the plate's top skin is clamped between fan and nut.
# M3x14 screws from above through the fan.
SKIN=1.2; Z0=H+PT-SKIN-M3_DEPTH
for sx in(-1,1):
    for sy in(-1,1):
        x,y=sx*FAN_PITCH/2,sy*FAN_PITCH/2
        part=part-Manifold.cylinder(PT+2,M3_HOLE/2,M3_HOLE/2,32).translate([x,y,H])
        part=part-Manifold.extrude(CrossSection.circle(M3_AF/np.sqrt(3),6).rotate(30),M3_DEPTH).translate([x,y,Z0])   # flats face +-X
        y0,y1=(y,PYH+1) if sy>0 else (-PYH-1,y)
        part=part-box(x-M3_AF/2,y0,Z0,x+M3_AF/2,y1,Z0+M3_DEPTH)
m=part.to_mesh(); t=trimesh.Trimesh(m.vert_properties[:,:3],m.tri_verts,process=True)
print('watertight',t.is_watertight,'bodies',len(t.split(only_watertight=False)),'vol',round(t.volume,1),'bounds',t.bounds.round(2).tolist())
export_held(t, sys.argv[1]+'/fan-duct-use.stl')
p=t.copy(); p.apply_transform(trimesh.transformations.rotation_matrix(np.pi,[1,0,0])); p.apply_translation(-p.bounds[0]); export_held(p, sys.argv[1]+'/fan-duct-print.stl')
