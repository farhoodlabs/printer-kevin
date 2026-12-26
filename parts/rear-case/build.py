"""kevin rear case, reworked for the SKR 2 alone (the Pi moves to the front case): Squirrelbrain's rear enclosure
redrawn with the board turned so its driver row runs along the rear wall under the lid's vent slots, and a 40 mm
intake fan behind a honeycomb grille in the lid, over the X and Y drivers.

Outer shape, frame interface, cable baffle seat and half-moon cable opening are his (Printables 303376, CC BY-NC-SA
4.0), measured from his parts and from his full machine model (Printables 310673).

Build frame: X from the bed extrusion's side face outward along the stem, Y from the stem's REAR face rearward,
Z up. That frame is left-handed on the machine, so the finished meshes are mirrored (X and Y swapped) at the end:
the output is in his part coordinates (x from the stem, y from the bed extrusion).
usage: build_rear.py outdir
"""
import sys, pickle, numpy as np, trimesh
from manifold3d import Manifold, CrossSection
from shapely.geometry import Polygon, Point, box as sbox, LineString
from shapely.geometry.polygon import orient
from shapely.ops import unary_union
from shapely import affinity
SEG=64
L,W,H=138.0,136.0,60.0
SEAM=29.16; FLOOR=4.0; LID=3.0; WALL=5.0; ZIN=H-LID
CT=12.17; CB=14.67
VC=11.17; VC0=4.67                  # corner bevels: rear / baffle corner, and rear / bed-extrusion corner
GLAND_Y,GLAND_Z=W-37.0,32.5
T_SLOTS=(15.0,45.0)
CUT=[(0,0),(37.5,0),(36,1.5),(36,8.5),(33.41,8.5),(8,33.91),(8,36.5),(1.5,36.5),(0,38)]
                                    # his lid's outline round the cast corner bracket (legs 35.5 long, 7.5 thick): it follows
                                    # the bracket above the seam; below the seam the corner stays square, as his
SETX,SET=54.0,4.0
PLATE_BOLTS=[(70.0,0),(100.0,0),(130.0,0),(130.0,1)]
M5_STEM=[(41.0,0)]; M5_BASE=[(23.0,0),(93.0,0)]          # his three M5, lower slots
MOON=(45.5,65.5,8.73,10.0)          # his half-moon cable opening, a quarter larger (the owner, 2026-12-25): slot 20 wide, r 10; his is 16 and r 8
SLOT_W,SLOT_P=3.0,6.0
RISER=(115.5,125.5,8.75,18.75,10.0) # the owner's cable cutout in the lid's corner by the Z riser (from kevin's lid, "wires-v5"), a quarter
                                    # larger (the owner, 2026-12-25; it was 18 x 7 and 10 x 15 with an 8 mm round): the
                                    # stem-side wall stops at 115.5 from the bed extrusion, the baffle-end wall starts 18.75 from the stem,
                                    # joined by a 10 mm concave quarter-round; open from the seam up
YMOTOR=(9.0,17.0,8.0)               # the Y motor's wire comes in at the corner of the rear wall by the bed extrusion (the owner,
                                    # 2026-12-25): a notch in the lower edge of the lid's rear wall, X range and height, round topped
# ---- SKR 2 (BTT size drawing: 109.67 x 84.30, holes 101.85 x 76.30). Board x from its left edge, y from its
# driver edge. Driver edge toward the rear wall; on the machine the board's right edge is then toward the bed extrusion.
BX,BY=124.0,121.0                   # build X of the board's left edge, build Y of its driver edge
BOARD=(109.67,84.30); HOLES=[(3.91,4.0),(105.76,4.0),(3.91,80.30),(105.76,80.30)]
SOCKETS=[11.4,33.1,54.8,76.5,98.2]; SOCKET_Y=15.35       # X, Y, (empty), Z, E; scaled from BTT's drawing, +-0.5
STICK_H=12.6; SINK_H=11.0            # above the board: 8.5 socket + 2.5 pin strip + 1.6 stepstick board (standard parts, not
                                    # measured on kevin), then the heatsink (11 tall, the owner). 9.0 was assumed until 2026-12-25
POST_H=5.0                          # board underside 5 above the floor
FAN=(110.0,41.5)                    # 40 mm intake fan at the stem-side edge near the Z riser (the owner, 2026-12-25; 2 further from the
                                    # stem since the riser cutout grew, to keep 3.4 of lid between it and a fan screw); it was first
                                    # drawn over the X and Y drivers. Air crosses the board to the vent slots over the driver row
N_SLOTS=15
FAN_PITCH=32.0
CL=0.2
def cs(poly):
    out=[]
    for p in getattr(poly,'geoms',[poly]):
        p=orient(p,1.0); out.append(np.asarray(p.exterior.coords)[:-1]); out+=[np.asarray(h.coords)[:-1] for h in p.interiors]
    return CrossSection(out)
def prism_z(poly,z0,z1): return Manifold.extrude(cs(poly),z1-z0).translate([0,0,z0])
def prism_x(poly_yz,x0,x1): return Manifold.extrude(cs(poly_yz),x1-x0).transform(np.array([[0,0,1,x0],[1,0,0,0],[0,1,0,0]],float))
def cyl(x,y,z0,z1,r): return Manifold.cylinder(z1-z0,r,r,SEG).translate([x,y,z0])
def cyl_y(x,z,y0,y1,r): return Manifold.cylinder(y1-y0,r,r,SEG).rotate([-90,0,0]).translate([x,y0,z])
def prism_y(poly_zx,y0,y1): return Manifold.extrude(cs(poly_zx),y1-y0).transform(np.array([[0,1,0,0],[0,0,1,y0],[1,0,0,0]],float))
def cyl_x(y,z,x0,x1,r): return Manifold.cylinder(x1-x0,r,r,SEG).rotate([0,90,0]).translate([x0,y,z])
def box(x0,y0,z0,x1,y1,z1): return Manifold.cube([x1-x0,y1-y0,z1-z0]).translate([x0,y0,z0])
def hexagon(r,rot=0): return Polygon([(r*np.cos(np.radians(rot+60*i)),r*np.sin(np.radians(rot+60*i))) for i in range(6)])
def stadium(x0,y0,x1,y1,r): return LineString([(x0,y0),(x1,y1)]).buffer(r,32)
def halfspace(n,d):
    n=np.array(n,float); z=n/np.linalg.norm(n); x=np.cross([0,0,1.0],z)
    x=np.array([1.0,0,0]) if np.linalg.norm(x)<1e-9 else x/np.linalg.norm(x); y=np.cross(z,x)
    return Manifold.cube([2000,2000,1000]).translate([-1000,-1000,-1000]).transform(np.c_[x,y,z,z*d/np.linalg.norm(n)])
NUTS=[]                             # every nut seat in the BOTTOM, for tools/checks/rear_case_nuts.py: x, y, floor of the slot, direction, reach, what
def nut_trap(x,y,z,ang,reach,af=5.8,h=3.0,up=1.0,down=0.0,flare=0.6,mouth=3.0,what=None):
    """A slot for an M3 hex nut (5.5 across flats, 2.4 thick) that slides in on its flats from `reach` away, with a hex seat on
    the screw's line. The printed bottom of 2026-12-26 had these 2.6 or 2.7 tall with square edges, and the board's four started
    0.5 above the floor: the owner found the nuts obnoxious to get in (issue #31). Now the slot is 3.0 tall, and over its last
    `mouth` mm it opens out: `flare` wider on each side, `up` taller above and `down` below. The seat is unchanged in plan."""
    r=af/np.sqrt(3)
    g=unary_union([affinity.rotate(hexagon(r,0),ang,origin=(0,0)),affinity.rotate(sbox(0,-af/2,reach,af/2),ang,origin=(0,0))])   # a corner of the
    # hexagon leads, as the nut's does when it slides in on its flats (until 2026-12-25 a flat led, which stopped the nut 0.3 short of the hole)
    lead=Manifold.batch_hull([box(reach-mouth,-af/2,z,reach-mouth+0.01,af/2,z+h),box(reach-0.01,-af/2-flare,z-down,reach+0.6,af/2+flare,z+h+up)])
    if what: NUTS.append((x,y,z,ang,reach,what))
    return prism_z(affinity.translate(g,x,y),z,z+h)+lead.rotate([0,0,ang]).translate([x,y,0])

# ---------------- shell (his outer planes; the rear wall is a plain 5 mm wall now that the Pi opening is gone)
plan_low=Polygon([(0,0),(L,0),(L,W-VC),(L-VC,W),(VC0,W),(0,W-VC0)]).difference(sbox(SETX,-1,L+1,SET))
plan_high=plan_low.difference(Polygon(CUT))
p_out=Polygon([(0,0),(W-CB,0),(W,CB),(W,H-CT),(W-CT,H),(0,H)])
t=3.0*np.sqrt(2)
p_in =Polygon([(WALL,FLOOR),(W-CB-t+FLOOR,FLOOR),(W-WALL,CB+t-WALL),(W-WALL,H-CT-t+WALL),(W-CT-t+LID,ZIN),(WALL,ZIN)])
OUT_PLANES=[((1,0,-1),L-9.5),((1,0,1),L+55.5),                                  # chamfers under and along the top of the baffle end
            ((1,2,-1),377.27+(L-138)+2*(W-136)),((1,2,1),439.78+(L-138)+2*(W-136)),   # corner facets, rear / baffle corner
            ((-1,2,-1),245.78+2*(W-136)),((-1,2,1),308.27+2*(W-136))]            # corner facets, rear / bed-extrusion corner
def stack(lo,hi): return prism_z(lo,-1,SEAM)+prism_z(hi,SEAM-0.001,H+1)
outer=prism_x(p_out,-1,L+1)^stack(plan_low,plan_high)
for n,d in OUT_PLANES: outer=outer^halfspace(n,d)
inner=prism_x(p_in,-1,L+1)^stack(plan_low.buffer(-WALL,join_style=2),plan_high.buffer(-WALL,join_style=2))
inner=inner^halfspace((1,0,-1),L-9.5-t)
for n,d in OUT_PLANES[2:]: inner=inner^halfspace(n,d-3.0*np.sqrt(6))
case=outer-inner

# ---------------- lid: vent slots over the whole driver row, intake grille + fan at the stem-side edge near the Z riser
k=1/np.sqrt(2); CHL=CT*np.sqrt(2)
mid=BX-(SOCKETS[0]+SOCKETS[-1])/2
slot_x=[mid+(i-(N_SLOTS-1)/2)*SLOT_P for i in range(N_SLOTS)]      # centred on the driver row, over all five sockets
for xc in slot_x:
    a=Manifold.extrude(cs(stadium(0,4.2+SLOT_W/2,0,CHL+3,SLOT_W/2)),9.0).translate([0,0,-1.0])
    a=a.transform(np.array([[1,0,0,xc],[0,-k,-k,W],[0,k,-k,H-CT]],float))
    case=case-a-prism_z(stadium(xc,W-CT-5+SLOT_W/2,xc,W-CT+1,SLOT_W/2),ZIN-1,H+1)
cells=[]; px=6.2; py=px*np.sqrt(3)/2
for j in range(-4,5):
    for i in range(-4,5):
        cx=i*px+(px/2 if j%2 else 0); cy=j*py
        if np.hypot(cx,cy)<=15.6: cells.append(affinity.translate(hexagon(2.5/np.cos(np.pi/6),30),FAN[0]+cx,FAN[1]+cy))
case=case-prism_z(unary_union(cells),ZIN-1,H+1)
for sx in(-1,1):
    for sy in(-1,1):
        x,y=FAN[0]+sx*FAN_PITCH/2,FAN[1]+sy*FAN_PITCH/2
        case=case-cyl(x,y,ZIN-1,H+1,1.7)-Manifold.cylinder(1.6,1.7,3.3,SEG).translate([x,y,H-1.6+0.01])

# ---------------- his cable baffle seat on the outward end
def octo(s,c): h=s/2; return Polygon([(-h+c,-h),(h-c,-h),(h,-h+c),(h,h-c),(h-c,h),(-h+c,h),(-h,h-c),(-h,-h+c)])
FLANGE=Polygon([(0,11),(0,2),(2,0),(11,0),(13,2),(25,2),(27,0),(36,0),(38,2),(38,11),(36,13),(36,25),(38,27),(38,36),(36,38),
                (27,38),(25,36),(13,36),(11,38),(2,38),(0,36),(0,27),(2,25),(2,13)])
seat=affinity.translate(FLANGE.buffer(0.3,join_style=2),GLAND_Y-19,GLAND_Z-19)
case=case+Manifold.batch_hull([prism_x(affinity.translate(octo(45,4.05),GLAND_Y,GLAND_Z),L-0.01,L),
                               prism_x(affinity.translate(octo(42,3.2),GLAND_Y,GLAND_Z),L+1.49,L+1.5)])
case=case+box(L-5.5,GLAND_Y-21,GLAND_Z-17,L-WALL+0.01,GLAND_Y+21,GLAND_Z+17)
case=case-prism_x(seat,L-1.5,L+3)
case=case-cyl_x(GLAND_Y,GLAND_Z,L-6.5,L+3,11.0)-Manifold.cylinder(3.0,14.0,11.0,SEG).rotate([0,90,0]).translate([L-5.51,GLAND_Y,GLAND_Z])
for sy in(-16,16):
    for sz in(-16,16): case=case-cyl_x(GLAND_Y+sy,GLAND_Z+sz,L-6.5,L+3,2.0)

# ---------------- his half-moon cable opening (Y cable chain, and the link to the front case)
moon=unary_union([sbox(MOON[0],-2,MOON[1],MOON[2]),Point((MOON[0]+MOON[1])/2,MOON[2]).buffer(MOON[3],96)])
case=case-prism_z(moon,SEAM,H+1)

# ---------------- the owner's cable cutout by the Z riser
riser=unary_union([sbox(RISER[0],-5,L+5,RISER[2]),sbox(RISER[1],-5,L+5,RISER[3]),Point(RISER[1],RISER[2]).buffer(RISER[4],96)])
case=case-prism_z(riser,SEAM,H+1)

# ---------------- the Y motor's wire: laid over the BOTTOM's rear wall, the notch in the lid comes down over it
r_=(YMOTOR[1]-YMOTOR[0])/2
ymotor=unary_union([sbox(SEAM-1,YMOTOR[0],SEAM+YMOTOR[2]-r_,YMOTOR[1]),Point(SEAM+YMOTOR[2]-r_,(YMOTOR[0]+YMOTOR[1])/2).buffer(r_,48)])

# ---------------- frame
for x,i in M5_STEM: case=case-cyl_y(x,T_SLOTS[i],-1,12,2.75)-cyl_y(x,T_SLOTS[i],3.0,12,4.8)
for y,i in M5_BASE: case=case-cyl_x(y,T_SLOTS[i],-1,12,2.75)-cyl_x(y,T_SLOTS[i],3.0,12,4.8)
for x,i in PLATE_BOLTS: case=case-cyl_y(x,T_SLOTS[i],SET-1,SET+WALL+1,6.0)

# ---------------- split: the two frame-side walls are full height on the BOTTOM beyond the cast corner
full_plan=unary_union([sbox(MOON[1],0,123.0,SET+WALL),sbox(0,38+WALL,WALL,120.0)])   # the stem-side wall is the BOTTOM's only past the half-moon; the short piece before it hangs from the lid, as his
low=box(-5,-5,-5,L+10,W+10,SEAM)
bottom=case^(low+prism_z(full_plan,SEAM-0.01,ZIN))
top=case-(low+prism_z(full_plan.buffer(CL,join_style=2),SEAM-0.01,ZIN))

top=top-prism_y(ymotor,W-WALL-1,W+1)

# ---------------- BOTTOM fittings
ZB=FLOOR+POST_H
for hx,hy in HOLES:
    x,y=BX-hx,BY-hy; ang=-90     # every nut goes in from the stem side. Until 2026-12-25 the two posts by the rear wall opened toward it,
                                 # where the wall's sloped foot left no room to push a nut in
    bottom=bottom+box(x-5,y-5,FLOOR-0.01,x+5,y+5,ZB-1.2)+cyl(x,y,ZB-1.3,ZB,3.4)   # 10 x 10: 2.1 beside the nut, 1.65 behind its corner
    bottom=bottom-cyl(x,y,FLOOR-2.5,ZB+1,1.7)-nut_trap(x,y,FLOOR,ang,5.5,what='board')   # the slot's floor is the case's floor, so a nut pushed along
                                 # the floor goes straight in (it was 0.5 above it). Hole 9.1 deep under the board's top: M3 x 6 or x 8
# lid screws: four, where his are, each in a block with 3.6 mm of plastic either side of its nut and 4 above it. Three are corbels on
# the full-height frame-side walls. The one at the baffle end is a column from the floor beside the board, split at the seam,
# because the BOTTOM carries that wall only to the seam. (Until 2026-12-25 three were 8.5 and 9.5 mm round posts with the nut slot cut most of the way through.)
# The two on the stem side stand in the gaps between the corner plate's bolt heads (70, 100, 130).
POSTS=[(128.0,120.0,180,5.0,None,3.4),(85.0,SET+WALL+4.25,90,4.25,36.0,4.5),(110.75,SET+WALL+4.25,90,4.25,36.0,4.5),(9.5,104.75,0,4.5,36.0,4.5)]
def lid_boss(x,y,ang,back,z0,grow=0.0,half=6.5,front=4.5):
    """A block for a lid screw: 13 wide, from `back` behind the screw (the wall) to 4.5 in front of it, where the nut slot opens.
    z0 None: a column from the floor. Otherwise a corbel on the wall: full section from z0 up, underside at 45 degrees below it."""
    if z0 is None: prof=[(FLOOR-0.01,-back-grow),(FLOOR-0.01,front+grow),(ZIN,front+grow),(ZIN,-back-grow)]
    else: prof=[(z0-(front+back),-back-grow),(z0,front+grow),(ZIN,front+grow),(ZIN,-back-grow)]
    if grow: prof=[(SEAM-0.01,-back-grow),(SEAM-0.01,front+grow),(ZIN+0.01,front+grow),(ZIN+0.01,-back-grow)]
    return prism_y(Polygon(prof),-half-grow,half+grow).rotate([0,0,ang]).translate([x,y,0])
for x,y,ang,back,z0,front in POSTS:
    if z0 is None:                               # split at the seam (the owner, 2026-12-25): the lower half stays on the BOTTOM's wall with
        blk=lid_boss(x,y,ang,back,z0,front=front)        # the nut in it, the upper half hangs from the lid, one M3 x 40 cap screw through both
        bottom=bottom+(blk^box(-500,-500,-5,500,500,SEAM))
        bottom=bottom-cyl(x,y,15.0,SEAM+1,1.7)-nut_trap(x,y,SEAM-4.0-3.0,ang,front+0.1,up=0.8,down=0.8,what='lid')
        top=top+((blk-box(-500,-500,-5,500,500,SEAM+0.2))^outer)
        top=top-cyl(x,y,SEAM-1,H+1,1.7)-cyl(x,y,ZIN-0.01,H+1,3.1)   # the head sits on the block, flush with the lid's top
        continue
    bottom=bottom+lid_boss(x,y,ang,back,z0,front=front)
    bottom=bottom-cyl(x,y,48.5,ZIN+1,1.7)-nut_trap(x,y,50.1,ang,front+0.1,up=0.8,down=0.8,what='lid')      # roof of the slot where it was, at 53.1
    top=top-lid_boss(x,y,ang,back,z0,grow=0.3,front=front)-cyl(x,y,ZIN-1,H+1,1.7)-Manifold.cylinder(1.6,1.7,3.3,SEG).translate([x,y,H-1.6+0.01])
bottom=bottom-prism_z(riser,SEAM,H+1)             # the block by the riser cutout stops at the cutout
# The lid-screw block at the baffle end stands 1.5 mm in front of the baffle seat's two rear insert holes, and it was added after
# they were cut, so it closed their inner ends: an M3 x 8 through the baffle's 3 mm flange bottomed out 1.5 mm early. The four
# holes are cut again here, through the block's edge. (Found 2026-12-26 by tools/checks/case_on_frame.py; the BOTTOM printed that
# day has the closed hole: use an M3 x 6 there, or drill 1.5 mm deeper.)
for sy in(-16,16):
    for sz in(-16,16):
        ih=cyl_x(GLAND_Y+sy,GLAND_Z+sz,L-6.5,L+3,2.0); bottom=bottom-ih; top=top-ih

# ---------------- lid: three 25 mm fans behind the vent slots, aimed at the drivers (the owner, 2026-12-25)
# The slotted chamfer is at 45 degrees straight above the driver row, so a fan lying against it points at the heatsinks.
# Each fan sits on a 45 degree shelf across the corner between the rear wall and the lid. Behind the shelf is a closed
# box whose only other openings are five of the fifteen slots, so the fan draws outside air. One fan is centred between
# the X and Y drivers, one over the empty middle socket, one between Z and the extruder. A box left without a fan is
# just a vent. Local frame of the shelf: x along the driver row, s up its slope from the rear wall to the lid, w out of
# its face toward the drivers.
FAN25=25.0; F25_PITCH=20.0; F25_OPEN=23.0; F25_T=10.0
kq=1/np.sqrt(2); KQ=169.6                       # shelf face: Y + Z = KQ, 26 long between the wall and the lid (0.5 spare each way)
YW=W-WALL; ZQ=KQ-YW; S0=(YW+ZIN-KQ)/kq/2        # s of the fan's centre
AQ=np.array([[1,0,0,0],[0,-kq,-kq,YW],[0,kq,-kq,ZQ]],float)
def loc(m): return m.transform(AQ)
def lbox(x0,s0,w0,x1,s1,w1): return loc(box(x0,s0,w0,x1,s1,w1))
def lprism(poly,w0,w1): return loc(prism_z(poly,w0,w1))
TS=2.4                                          # shelf thickness
FAN_X=[BX-(SOCKETS[0]+SOCKETS[1])/2, BX-SOCKETS[2], BX-(SOCKETS[3]+SOCKETS[4])/2]
BOXES=[(83.2,119.25),(53.2,85.2),(19.15,55.2)]   # each box's ends, set in the gaps between slots; neighbours share a wall
for (xa,xb) in BOXES:
    for xs in slot_x: assert not (xa-0.4<xs+1.5 and xa+2.4>xs-1.5) and not (xb-2.4<xs+1.5 and xb+0.4>xs-1.5), 'a box end is behind a slot'
slot_cut=Manifold()
for xc in slot_x:
    a=Manifold.extrude(cs(stadium(0,4.2+SLOT_W/2,0,CHL+3,SLOT_W/2)),9.0).translate([0,0,-1.0])
    slot_cut=slot_cut+a.transform(np.array([[1,0,0,xc],[0,-k,-k,W],[0,k,-k,H-CT]],float))+prism_z(stadium(xc,W-CT-5+SLOT_W/2,xc,W-CT+1,SLOT_W/2),ZIN-1,H+1)
fan25=[]
for xc,(xa,xb) in zip(FAN_X,BOXES):
    holes=[(xc+sx*F25_PITCH/2,S0+ss*F25_PITCH/2) for sx in(-1,1) for ss in(-1,1)]
    add=lbox(xa,-3,-TS,xb,29,0)+lbox(xa,-3,-9,xa+2,29,0)+lbox(xb-2,-3,-9,xb,29,0)
    for hx,hs in holes: add=add+lbox(hx-4.5,hs-4.5,-5.5,hx+4.5,hs+4.5,0)
    top=top+(add^outer)
    opening=Point(xc,S0).buffer(F25_OPEN/2,64)
    for hx,hs in holes: opening=opening.difference(Point(hx,hs).buffer(5.8/np.sqrt(3)+1.0,32))    # material kept round each nut
    top=top-lprism(opening,-6.5,0.5)
    for hx,hs in holes:
        ang=np.degrees(np.arctan2(S0-hs,xc-hx))
        r=5.8/np.sqrt(3); g=unary_union([affinity.rotate(hexagon(r,0),ang,origin=(0,0)),affinity.rotate(sbox(0,-2.9,5.5,2.9),ang,origin=(0,0))])
        top=top-lprism(Point(hx,hs).buffer(1.7,32),-6.8,0.5)-lprism(affinity.translate(g,hx,hs),-1.2-2.7,-1.2)   # M3 from the fan side, hex nut slid in from the opening
    f=trimesh.creation.box(bounds=[[xc-FAN25/2,S0-FAN25/2,0.0],[xc+FAN25/2,S0+FAN25/2,F25_T]]); f.apply_transform(np.vstack([AQ,[0,0,0,1]])); fan25.append(f)
top=top-slot_cut                                # the slots stay clear where a nut pad comes up behind them
aim=[YW-S0*kq-F25_T*kq, ZQ+S0*kq-F25_T*kq]      # centre of a fan's outlet (Y, Z)

# ---------------- lid: tie-down bridges for the fans' wiring (the owner, 2026-12-25)
# All four fans (three 25 mm, one 40 mm) are wired together to the electronics fan output, so the harness lives in the
# lid and leaves it as one plug. Each bridge is a bar on two feet under the lid; the wires lie along the bar and a zip
# tie goes through the gap under it (4.6 x 2.2: ties up to 3.6 wide). Two are between the 25 mm fans, on a line 7 in
# front of their top edges and clear of their air; three lead from the X/Y fan to the 40 mm fan.
TIES=[(52.9,99.0,0),(85.5,99.0,0),(118.0,99.0,0),(118.0,84.0,90),(118.0,69.0,90)]     # X, Y, direction of the wires
TIE_GAP,TIE_H,TIE_BAR,TIE_W,TIE_FOOT=4.6,2.2,1.6,4.0,2.0
def tie_bridge(x,y,ang):
    h=TIE_GAP/2; m=box(-h-TIE_FOOT,-TIE_W/2,ZIN-TIE_H-TIE_BAR,h+TIE_FOOT,TIE_W/2,ZIN-TIE_H+0.01)
    for sg in(-1,1): m=m+box(min(sg*h,sg*(h+TIE_FOOT)),-TIE_W/2,ZIN-TIE_H,max(sg*h,sg*(h+TIE_FOOT)),TIE_W/2,ZIN+0.2)
    return m.rotate([0,0,ang]).translate([x,y,0])
ties=Manifold()
for x,y,ang in TIES: ties=ties+tie_bridge(x,y,ang)
top=top+ties

def T(m,mirror=False):
    g=m.to_mesh(); v=np.asarray(g.vert_properties)[:,:3].copy(); f=np.asarray(g.tri_verts).copy()
    if mirror: v=v[:,[1,0,2]]; f=f[:,::-1]
    return trimesh.Trimesh(v,f,process=True)
out=sys.argv[1]
env=box(-1,-1,-1,L-1.0,W+1,H+1)
for piece in ((bottom^env)-outer).decompose():
    v=np.asarray(piece.to_mesh().vert_properties)[:,:3]; print('  outside the shell before trimming: %.2f mm3 at X %.1f..%.1f Y %.1f..%.1f Z %.1f..%.1f'%(piece.volume(),*np.c_[v.min(0),v.max(0)].ravel()))
bottom=bottom^(outer+box(L-0.02,-1,-1,L+3,W+1,H+1))        # nothing inside may stand out through the shell (the baffle seat's rim is beyond L)
print('outside the shell (should be 0): bottom %.3f mm3, top %.3f mm3'%(((bottom^env)-outer).volume(),((top^env)-outer).volume()))
for name,m in (('bottom',bottom),('top',top)):
    t_=T(m); print(f'{name:7s} watertight {t_.is_watertight} bodies {len(t_.split(only_watertight=False))} vol {t_.volume/1000:.1f} cm3 bounds {np.round(t_.bounds,2).tolist()}')
    t_.export(f'{out}/build-frame-{name}.stl')                # for the checks, in the build frame
    p=T(m,mirror=True)                                         # as on the machine
    p.export(f'{out}/assembled-{name}.stl')
    if name=='top': p.apply_transform(trimesh.transformations.rotation_matrix(np.pi,[1,0,0]))
    p.apply_translation(-p.bounds[0]); p.export(f'{out}/kevin-rear-case-{name}.stl'); print('   print file',p.extents.round(2),'watertight',p.is_watertight,'volume ok',p.volume>0)
# ---------------- reference bodies (build frame)
B=lambda a,b: trimesh.creation.box(bounds=[a,b])
zt=ZB+1.6
ref={'pcb':B([BX-BOARD[0],BY-BOARD[1],ZB],[BX,BY,zt]),'fan':B([FAN[0]-20,FAN[1]-20,ZIN-10.5],[FAN[0]+20,FAN[1]+20,ZIN-0.05]),
     'drivers':trimesh.util.concatenate([B([BX-s-7.65,BY-SOCKET_Y-10.2,zt],[BX-s+7.65,BY-SOCKET_Y+10.2,zt+STICK_H]) for i,s in enumerate(SOCKETS) if i!=2]),
     'sinks':trimesh.util.concatenate([B([BX-s-4.5,BY-SOCKET_Y-4.25,zt+STICK_H],[BX-s+4.5,BY-SOCKET_Y+4.25,zt+STICK_H+SINK_H]) for i,s in enumerate(SOCKETS) if i!=2]),
     'plugs':trimesh.util.concatenate([B([BX-s-6,BY-7.5,zt],[BX-s+6,BY-1.0,zt+11.0]) for s in SOCKETS]),
     'fan25':trimesh.util.concatenate(fan25)}
ties_mesh=T(ties); ties_mesh.export(f'{out}/ref-ties.stl')
pickle.dump(dict(ref=ref,L=L,W=W,FAN=FAN,BX=BX,BY=BY,slot_x=slot_x,ZB=ZB,FAN_X=FAN_X,BOXES=BOXES,aim=aim,TIES=TIES,NUTS=NUTS,FLOOR=FLOOR),open(f'{out}/ref.pkl','wb'))
print('25 mm fans at X',np.round(FAN_X,2).tolist(),'| outlet centre Y %.1f Z %.1f, pointing down and inward at 45 degrees: it meets the heatsink tops (Z %.1f) at Y %.1f; heatsinks span Y %.1f..%.1f; %.1f mm from outlet to heatsink top'%(aim[0],aim[1],zt+STICK_H+SINK_H,aim[0]-(aim[1]-zt-STICK_H-SINK_H),BY-SOCKET_Y-4.25,BY-SOCKET_Y+4.25,(aim[1]-zt-STICK_H-SINK_H)*np.sqrt(2)))
print('slots',len(slot_x),'at X',np.round(slot_x,1).tolist(),'| fan centre',np.round(FAN,2),'| sockets at X',[round(BX-s,1) for s in SOCKETS],'Y',BY-SOCKET_Y,'| heatsink tops Z',zt+STICK_H+SINK_H,'fan underside',ZIN-10.5)
