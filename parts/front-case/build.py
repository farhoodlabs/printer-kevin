"""kevin front case: a Squirrelbrain-style clamshell for the Pi 4 and a 10 A relay module, for the corner in FRONT of
the V-Minion's cross piece (stem). The Pi stands right side up on four fixed posts, its USB and Ethernet sockets toward
the cable baffle, its GPIO header along the front wall and its side ports toward the back. The front wall is plain.
(Until 2026-12-25 the Pi sat upside down on Squirrelbrain's Pi4_MOUNT in an opening in the front wall; the owner
dropped the mount.)

Profile, walls, chamfers, corner bevels, vent slots and gland seat are measured from Squirrelbrain's V-Minion
electronics enclosure (Printables 303376, CC BY-NC-SA 4.0). The frame it bolts to is measured from his full machine
model (Printables 310673, "RatRig_V-Minion with SB Mods 301223.step"); the front corner is the mirror image of the
rear one his case sits in, except that the Y idler starts 80 mm forward of the stem.

Frame (right-handed): X from the bed extrusion's side face (X=0) outward along the stem. Y from the stem's front
face (Y=0) toward the printer's front; the Pi wall is the face at Y=W. Z up from the extrusions' underside.
usage: build.py outdir
"""
import sys, pickle, numpy as np, trimesh
from manifold3d import Manifold, CrossSection
from shapely.geometry import Polygon, box as sbox, LineString
from shapely.geometry.polygon import orient
from shapely.ops import unary_union
from shapely import affinity
SEG=64
IDX0=6.0                            # the end wall stands 6 off the bed extrusion beside the Y idler
# ---- Squirrelbrain's profile
L,W,H=138.0,104.0,60.0       # his length (139.5 with the baffle rim): it stops 5.5 short of the side leg
SEAM=29.16; FLOOR=4.0; LID=3.0; WALL=5.0
CT=12.17; CB=14.67                  # lid chamfer (vent slots) and underside chamfer on the front side
ZIN=H-LID
VC=11.17                            # 45 degree bevel on the Pi / baffle corner
# his other outer bevels at the baffle end, as planes n.p <= d in this frame (read from his BOTTOM and TOP):
END_PLANES=[((1,0,-1),L-9.5),         # 9.5 chamfer under the baffle end
            ((1,0,1),L+55.5),         # 4.5 chamfer along its top edge
            ((1,2,-1),313.27-138.0+L),# lower corner facet between the Pi side's underside chamfer and the corner bevel
            ((1,2,1),375.78-138.0+L)] # upper corner facet
# the corner by the Y idler: his case's corner at the bed-extrusion end of that face (a 4.67 bevel and two facets), as planes
# read from his parts and moved 6 in with the end wall, which stands off the bed extrusion there for the idler
IDLER_PLANES=[((-1,1,0),W-IDX0-4.68),((-1,2,-1),2*W-IDX0-26.22),((-1,2,1),2*W-IDX0+36.27)]
SLOT_W,SLOT_P=3.0,6.0
SLOT_X=[27.2+SLOT_P*i for i in range(15)]   # the rear case's fifteen slots, at the same distances from the bed extrusion,
                                    # so the two rows face each other across the stem (the owner, 2026-12-25)
# ---- Raspberry Pi 4, right side up: u along the board from the SD end, v across it from the side ports to the GPIO edge
PI_X,PI_Y=15.6,38.5                 # case X of the SD-end edge (USB socket faces 29 from the end wall, as his), case Y of the
                                    # side-port edge (1.5 clear of the relay board)
PI_ZT=18.9                          # board top: USB and Ethernet sockets at the height they have in his case (18.9..34.9)
PI_HOLES=[(3.5,3.5),(61.5,3.5),(3.5,52.5),(61.5,52.5)]   # 2.7 holes, 58 x 49
GLAND_Y,GLAND_Z=W-37.0,32.5         # his gland sits 37 from the front face; the Pi's USB 3 sockets are in line with it
# ---- frame, from his full model (case frame)
T_SLOTS=(15.0,45.0)                 # 3060 slot centres
CUT=[(0,0),(37.5,0),(36,1.5),(36,8.5),(33.41,8.5),(8,33.91),(8,36.5),(1.5,36.5),(0,38)]
                                    # his lid's outline round the cast corner bracket (legs 35.5 long, 7.5 thick): it follows
                                    # the bracket above the seam; below the seam the corner stays square, as his
SETX,SET=54.0,4.0                   # corner plate on the stem's face from X 55, 3 thick: wall stands 4 off (as his)
PLATE_BOLTS=[(70.0,0),(100.0,0),(130.0,0),(130.0,1)]   # M6 heads on that plate, reaching 9 from the stem
IDY,IDX=79.0,IDX0                   # Y idler from Y 80, 5 proud of the bed extrusion
IDLER_BOLTS=[(90.0,0),(90.0,1)]     # its M6 heads, reaching 11 from the bed extrusion
M5_STEM=[(41.0,0)]                  # M5 into the stem's lower slot, where his is
M5_BASE=[(23.0,0),(70.0,0)]         # two into the bed extrusion's lower slot (his: 23 and 93; the idler is in the way of 93)
LEG=(min(143.5,L),31.5)             # side leg: X from 145, Y to 30 (20 tall). Only a case longer than his has to step back round it
MOON=(45.5,65.5,8.73,10.0)          # cable opening matching the rear lid's: slot X 45.5..65.5 in the stem-side wall, open
                                    # from the seam up, and a half-round r 10 in the lid centred 8.73 in (his lid, mirrored, a quarter larger:
                                    # the owner, 2026-12-25; his is 16 wide, r 8)
FAN=(88.0,31.0); FAN_PITCH=32.0    # 40 x 40 x 10 exhaust fan (5 V, off the Pi's supply) under a honeycomb grille in the lid, at the
                                    # back over the relay: air comes in at the front slots, crosses the Pi's component side
                                    # and leaves at the back (the owner, 2026-12-25)
# ---- console: the BOTTOM carries the screen. Two cheeks and a floor run forward from the front wall; the screen's back plate
# (parts/screen-mount) lies on the cheeks' sloped edges at 45 degrees and closes the console. Nothing is lower than the case's floor.
# Screen frame as in parts/screen-mount/build.py: x to the viewer's right, y into the printer, z up the plate.
SC_X,SC_Z0,SC_GAP,SC_T=68.0,30.0,6.0,6.0   # screen centre X (1.5 clear of the idler), height of its centre, plate to the lid's chamfer, plate thickness
SC_BEZEL=[(sx*56.5,sz*24.0) for sx in(-1,1) for sz in(-1,1)]   # the front frame's four M3 x 25, into hex nuts in the cheeks
SC_NUT_Y=(7.8,10.5)
POWER=(18.0,32.0,118.0,128.0)       # power comes up through the console's floor at the front corner by the bed extrusion (the owner,
                                    # 2026-12-25: 24 V and 5 V feeds in heavy silicone): an oval 14 x 10, room for four 4.5 mm wires
POWER_WIN=(25.0,41.0,5.0,15.0)      # and passes into the case under the Pi through a window in the front wall's foot: X range, Z range
POWER_TIE=(33.0,80.0)               # a tie-down bridge on the floor just inside, as the rear lid's
RIBBON=(91.0,111.0,6.0)             # notch in the lower edge of the lid's front wall: X range, height above the seam (the Pi's
                                    # Ethernet socket stands 3.2 above the seam just inside it; the ribbon passes over it)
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
    """Solid of all points with n.p <= d (n need not be a unit vector)."""
    n=np.array(n,float); z=n/np.linalg.norm(n); x=np.cross([0,0,1.0],z)
    x=np.array([1.0,0,0]) if np.linalg.norm(x)<1e-9 else x/np.linalg.norm(x); y=np.cross(z,x)
    return Manifold.cube([2000,2000,1000]).translate([-1000,-1000,-1000]).transform(np.c_[x,y,z,z*d/np.linalg.norm(n)])
def nut_trap(x,y,z,ang,reach,af=5.8,h=2.7):
    r=af/np.sqrt(3)
    g=unary_union([affinity.rotate(hexagon(r,0),ang,origin=(0,0)),affinity.rotate(sbox(0,-af/2,reach,af/2),ang,origin=(0,0))])   # a corner of the
    # hexagon leads, as the nut's does when it slides in on its flats (until 2026-12-25 a flat led, which stopped the nut 0.3 short of the hole)
    return prism_z(affinity.translate(g,x,y),z,z+h)

# ---------------- shell
plan=Polygon([(0,0),(L,0),(L,W-VC),(L-VC,W),(0,W)])
plan=plan.difference(sbox(SETX,-1,L+1,SET)).difference(sbox(-1,IDY,IDX,W+1)).difference(sbox(LEG[0],-1,L+1,LEG[1]))
plan_hi=plan.difference(Polygon(CUT))
def stack(lo,hi): return prism_z(lo,-1,SEAM)+prism_z(hi,SEAM-0.001,H+1)
p_out=Polygon([(0,0),(W-CB,0),(W,CB),(W,H-CT),(W-CT,H),(0,H)])
t=3.0*np.sqrt(2)                     # 3 mm of wall along the chamfers
p_in =Polygon([(WALL,FLOOR),(W-CB-t+FLOOR,FLOOR),(W-WALL,CB+t-WALL),(W-WALL,H-CT-t+WALL),(W-CT-t+LID,ZIN),(WALL,ZIN)])
outer=prism_x(p_out,-1,L+1)^stack(plan,plan_hi)
for n,d in END_PLANES+IDLER_PLANES: outer=outer^halfspace(n,d)
inner=prism_x(p_in,-1,L+1)^stack(plan.buffer(-WALL,join_style=2),plan_hi.buffer(-WALL,join_style=2))
inner=inner^halfspace((1,0,-1),L-9.5-t)                    # 3 mm of wall along the chamfer under the baffle end, as his
for n,d in END_PLANES[2:]+IDLER_PLANES[1:]: inner=inner^halfspace(n,d-3.0*np.sqrt(6))   # and behind the four corner facets
case=outer-inner

# ---------------- vent slots across the lid chamfer, as the rear case's
k=1/np.sqrt(2); CHL=CT*np.sqrt(2)
for xc in SLOT_X:
    a=Manifold.extrude(cs(stadium(0,4.2+SLOT_W/2,0,CHL+3,SLOT_W/2)),9.0).translate([0,0,-1.0])
    a=a.transform(np.array([[1,0,0,xc],[0,-k,-k,W],[0,k,-k,H-CT]],float))
    case=case-a-prism_z(stadium(xc,W-CT-5+SLOT_W/2,xc,W-CT+1,SLOT_W/2),ZIN-1,H+1)

# ---------------- exhaust fan grille in the lid (same grille as the rear case's intake)
gc=[]; gpx=6.2; gpy=gpx*np.sqrt(3)/2
for j in range(-4,5):
    for i in range(-4,5):
        cx=i*gpx+(gpx/2 if j%2 else 0); cy=j*gpy
        if np.hypot(cx,cy)<=15.6: gc.append(affinity.translate(hexagon(2.5/np.cos(np.pi/6),30),FAN[0]+cx,FAN[1]+cy))
case=case-prism_z(unary_union(gc),ZIN-1,H+1)
for sx in(-1,1):
    for sy in(-1,1):
        x,y=FAN[0]+sx*FAN_PITCH/2,FAN[1]+sy*FAN_PITCH/2
        case=case-cyl(x,y,ZIN-1,H+1,1.7)-Manifold.cylinder(1.6,1.7,3.3,SEG).translate([x,y,H-1.6+0.01])

# ---------------- cable baffle seat on the outward end, copied from his: a rim 1.5 proud with a 45 degree outer edge,
# a recess 1.5 into the wall shaped to the baffle's keyed flange (+0.3), a 22 mm hole flared to 28 inside, and four
# 4.0 mm holes for M3x5x4 heat-set inserts on 32 x 32. The wall is 5.5 thick behind it.
def octo(s,c): h=s/2; return Polygon([(-h+c,-h),(h-c,-h),(h,-h+c),(h,h-c),(h-c,h),(-h+c,h),(-h,h-c),(-h,-h+c)])
FLANGE=Polygon([(0,11),(0,2),(2,0),(11,0),(13,2),(25,2),(27,0),(36,0),(38,2),(38,11),(36,13),(36,25),(38,27),(38,36),(36,38),
                (27,38),(25,36),(13,36),(11,38),(2,38),(0,36),(0,27),(2,25),(2,13)])      # his CASE_CABLE_PASSTHROUGH, 3 thick
seat=affinity.translate(FLANGE.buffer(0.3,join_style=2),GLAND_Y-19,GLAND_Z-19)
case=case+Manifold.batch_hull([prism_x(affinity.translate(octo(45,4.05),GLAND_Y,GLAND_Z),L-0.01,L),
                               prism_x(affinity.translate(octo(42,3.2),GLAND_Y,GLAND_Z),L+1.49,L+1.5)])
case=case+box(L-5.5,GLAND_Y-21,GLAND_Z-17,L-WALL+0.01,GLAND_Y+21,GLAND_Z+17)
case=case-prism_x(seat,L-1.5,L+3)
case=case-cyl_x(GLAND_Y,GLAND_Z,L-6.5,L+3,11.0)-Manifold.cylinder(3.0,14.0,11.0,SEG).rotate([0,90,0]).translate([L-5.51,GLAND_Y,GLAND_Z])
for sy in(-16,16):
    for sz in(-16,16): case=case-cyl_x(GLAND_Y+sy,GLAND_Z+sz,L-6.5,L+3,2.0)
# flat notch at the seam beside the gland: thin wires are laid in before the lid goes on (the DSI ribbon leaves at the front)
case=case-prism_x(stadium(12.6,SEAM,27.4,SEAM,1.6),LEG[0]-WALL-1,LEG[0]+1)

# ---------------- cable opening toward the rear case, opposite the rear lid's half-moon
from shapely.geometry import Point
moon=unary_union([sbox(MOON[0],-2,MOON[1],MOON[2]),Point((MOON[0]+MOON[1])/2,MOON[2]).buffer(MOON[3],96)])
case=case-prism_z(moon,SEAM,H+1)

# ---------------- frame: M5 into T-nuts (heads inside) and clearance for the frame's own bolt heads
for x,i in M5_STEM: case=case-cyl_y(x,T_SLOTS[i],-1,12,2.75)-cyl_y(x,T_SLOTS[i],3.0,12,4.8)
for y,i in M5_BASE: case=case-cyl_x(y,T_SLOTS[i],-1,12,2.75)-cyl_x(y,T_SLOTS[i],3.0,12,4.8)
for x,i in PLATE_BOLTS: case=case-cyl_y(x,T_SLOTS[i],SET-1,SET+WALL+1,6.0)
for y,i in IDLER_BOLTS: case=case-cyl_x(y,T_SLOTS[i],IDX-1,IDX+WALL+1,6.0)

# ---------------- split: the two frame-side walls and the diagonal are full height on the BOTTOM
full_plan=unary_union([sbox(MOON[1],0,123.0,SET+WALL),sbox(0,38+WALL,IDX+WALL,IDY)])   # each stops short of the frame-bolt hole in the upper slot, so no lip is left over it   # the stem-side wall is the BOTTOM's only past the half-moon; the short piece before it hangs from the lid, as his
low=box(-5,-5,-5,L+10,W+10,SEAM)
bottom=case^(low+prism_z(full_plan,SEAM-0.01,ZIN))
top=case-(low+prism_z(full_plan.buffer(CL,join_style=2),SEAM-0.01,ZIN))

# ---------------- BOTTOM fittings
# lid screws: three, where his are, each in a block with 3.6 mm of plastic either side of its nut and 4 above it. A and B are corbels
# on the full-height frame-side walls. E is at the end wall, which the BOTTOM carries only to the seam, so it is a column from the
# floor, 10 x 13, split at the seam. (Until 2026-12-25 these were 8.5 and 9.5 mm round posts with the nut slot cut most of the way through them.)
POSTS={'A':(7.25,56.0,0,2.25,36.0),'B':(117.5,SET+WALL+4.25,90,4.25,36.0),'E':(L-10.0,33.5,180,5.0,None)}   # x, y, way the slot opens, wall behind, corbel from
def lid_boss(x,y,ang,back,z0,grow=0.0,half=6.5,front=4.5):
    """A block for a lid screw: 13 wide, from `back` behind the screw (the wall) to 4.5 in front of it, where the nut slot opens.
    z0 None: a column from the floor. Otherwise a corbel on the wall: full section from z0 up, underside at 45 degrees below it."""
    if z0 is None: prof=[(FLOOR-0.01,-back-grow),(FLOOR-0.01,front+grow),(ZIN,front+grow),(ZIN,-back-grow)]
    else: prof=[(z0-(front+back),-back-grow),(z0,front+grow),(ZIN,front+grow),(ZIN,-back-grow)]
    if grow: prof=[(SEAM-0.01,-back-grow),(SEAM-0.01,front+grow),(ZIN+0.01,front+grow),(ZIN+0.01,-back-grow)]
    return prism_y(Polygon(prof),-half-grow,half+grow).rotate([0,0,ang]).translate([x,y,0])
for n,(x,y,ang,back,z0) in POSTS.items():
    if z0 is None:                               # split at the seam (the owner, 2026-12-25): the lower half stays on the BOTTOM's wall with
        blk=lid_boss(x,y,ang,back,z0)        # the nut in it, the upper half hangs from the lid, one M3 x 40 cap screw through both
        bottom=bottom+(blk^box(-500,-500,-5,500,500,SEAM))
        bottom=bottom-cyl(x,y,15.0,SEAM+1,1.7)-nut_trap(x,y,SEAM-4.0-2.7,ang,4.5+0.1)
        top=top+((blk-box(-500,-500,-5,500,500,SEAM+0.2))^outer)
        top=top-cyl(x,y,SEAM-1,H+1,1.7)-cyl(x,y,ZIN-0.01,H+1,3.1)   # the head sits on the block, flush with the lid's top
        continue
    bottom=bottom+lid_boss(x,y,ang,back,z0)
    bottom=bottom-cyl(x,y,48.5,ZIN+1,1.7)-nut_trap(x,y,50.4,ang,4.6)
    top=top-lid_boss(x,y,ang,back,z0,grow=0.3)-cyl(x,y,ZIN-1,H+1,1.7)-Manifold.cylinder(1.6,1.7,3.3,SEG).translate([x,y,H-1.6+0.01])
# the notch for the screen's ribbon in the lid
top=top-prism_y(sbox(SEAM-3,RIBBON[0],SEAM+RIBBON[2],RIBBON[1]).buffer(-1.5,join_style=2).buffer(1.5,quad_segs=16),W-WALL-1,W+1)
# ---------------- console
kc=np.sqrt(0.5); SC_Y0=W+(H-CT)+SC_GAP*np.sqrt(2)+2*SC_T*kc-SC_Z0
MC=np.array([[-1,0,0,SC_X],[0,-kc,-kc,SC_Y0],[0,-kc,kc,SC_Z0]],float)          # screen frame -> case frame
def PC(z,y=SC_T): return (SC_Y0-(y+z)*kc, SC_Z0+(z-y)*kc)
def QC(Y,Z): return (((SC_Y0-Y)-(Z-SC_Z0))/(2*kc), ((SC_Y0-Y)+(Z-SC_Z0))/(2*kc))
def swap(poly):
    f=lambda ring:[(b_,a_) for a_,b_ in ring.coords]
    return unary_union([Polygon(f(q.exterior),[f(h) for h in q.interiors]) for q in getattr(poly,'geoms',[poly])])
cheek=Polygon([(W-4.0,0.0),(W-4.0,SEAM-0.36),(W+0.6,SEAM-0.36),PC(30.0,11.0),PC(30.0),PC(-34.6),(PC(-34.6)[0],0.0)])   # side view: rooted in
                                    # the front wall below the seam, 0.6 clear of the lid above it, its sloped edge the back of the plate
cheek_f=Polygon([QC(*q) for q in cheek.exterior.coords[:-1]])
ends_f=cheek_f.intersection(unary_union([sbox(0,18.5,26,40),sbox(0,-40,26,-18.5)]))    # 2.5 thicker inward round the nuts
con_f=Manifold()
for sx in(-1,1):
    x0,x1=sorted((sx*52.5,sx*60.5)); con_f=con_f+prism_x(cheek_f,x0,x1)
    x0,x1=sorted((sx*50.0,sx*52.6)); con_f=con_f+prism_x(ends_f,x0,x1)
lip=Polygon([(153.0,0.0),(PC(-34.6)[0],0.0),PC(-34.6),(PC(-34.6)[0]-(FLOOR-PC(-34.6)[1]),FLOOR),(153.0,FLOOR)])           # under the plate's lower edge
console=con_f.transform(MC)+box(SC_X-60.5,W-15.0,0.0,SC_X+60.5,153.01,FLOOR)+prism_x(lip,SC_X-60.5,SC_X+60.5)
rr=5.8/np.sqrt(3)
for x,z in SC_BEZEL:
    if x<0: trap=unary_union([affinity.translate(hexagon(rr,0),x,z),sbox(-62.0,z-2.9,x,z+2.9)])      # outward cheek: the nut goes in from outside
    else:                                                               # cheek by the idler: from the middle of the plate's height
        zi=np.sign(z)*8.0; trap=unary_union([affinity.translate(hexagon(rr,90),x,z),sbox(x-2.9,min(z,zi),x+2.9,max(z,zi))])
    console=console-(Manifold.cylinder(18.0-SC_T+1,1.7,1.7,SEG).rotate([-90,0,0]).translate([x,SC_T-1,z])+prism_y(swap(trap),*SC_NUT_Y)).transform(MC)
console=console-(halfspace((0,1,0),W)^halfspace((0,0,-1),0.0)^halfspace((0,1,-1),W-CB)^halfspace((0,0,1),SEAM))   # stay out of the BOTTOM's own outline
console=console^halfspace((0,1,1),SC_Y0+SC_Z0-2*SC_T*kc)            # nothing in front of the plate's back
bottom=bottom+console
# power: up through the console's floor, into the case through the front wall's foot, tied down inside
x0,x1,y0,y1=POWER; rr_=(y1-y0)/2; oval=stadium(x0+rr_,(y0+y1)/2,x1-rr_,(y0+y1)/2,rr_)
bottom=bottom-prism_z(oval,-1,FLOOR+1)
for z0,z1,a_,b_ in((-0.01,0.8,0.8,0.0),(FLOOR-0.8,FLOOR+0.01,0.0,0.8)):     # 0.8 chamfer on both edges, for the silicone
    bottom=bottom-Manifold.batch_hull([prism_z(oval.buffer(a_),z0,z0+0.001),prism_z(oval.buffer(b_),z1-0.001,z1)])
bottom=bottom-prism_y(sbox(POWER_WIN[2],POWER_WIN[0],POWER_WIN[3],POWER_WIN[1]).buffer(-2.0,join_style=2).buffer(2.0,quad_segs=12),W-18.0,W+1.0)
tx,ty=POWER_TIE
bottom=bottom+box(tx-2.0,ty-4.3,FLOOR+2.2,tx+2.0,ty+4.3,FLOOR+3.8)+box(tx-2.0,ty-4.3,FLOOR-0.01,tx+2.0,ty-2.3,FLOOR+3.8)+box(tx-2.0,ty+2.3,FLOOR-0.01,tx+2.0,ty+4.3,FLOOR+3.8)
# Raspberry Pi: four posts, each a 9 x 9 pillar with a 6 mm boss 3 tall under the board (the Pi's keep-out round its
# holes is 6 mm), an M2.5 screw from above and an M2.5 hex nut in a slot under the pillar's shoulder
PI_ZB=PI_ZT-1.6
for (u,v),ang in zip(PI_HOLES,(-90,180,-90,-90)):
    x,y=PI_X+u,PI_Y+v
    bottom=bottom+((box(x-4.5,y-4.5,FLOOR-0.01,x+4.5,y+4.5,PI_ZB-3.0)+cyl(x,y,PI_ZB-3.01,PI_ZB,3.0))^outer)   # kept inside the shell: the
                                                                    # front pair stand where the underside chamfer comes in
    bottom=bottom-cyl(x,y,PI_ZB-10.0,PI_ZB+1,1.45)-nut_trap(x,y,PI_ZB-3.0-1.2-2.4,ang,5.5,af=5.3,h=2.4)
# relay (24 V DC, so no divider): 45 x 20 M3 pattern, board 50 x 26, 6 mm standoffs 10 x 10 with nut slots
RX,RY=85.0,SET+WALL+2+13.0
for sx in(-1,1):
    for sy in(-1,1):
        x,y=RX+sx*22.5,RY+sy*10.0
        bottom=bottom+box(x-5,y-5,FLOOR-0.01,x+5,y+5,FLOOR+6)
        bottom=bottom-cyl(x,y,FLOOR-1.0,FLOOR+7,1.7)-nut_trap(x,y,FLOOR+1.4,90 if sy<0 else -90,5.5,h=2.6)   # the nuts go in from between
                                                # the posts: lid post B stands 1.3 from the end of the one nearest it

def T(m):
    g=m.to_mesh(); return trimesh.Trimesh(np.asarray(g.vert_properties)[:,:3],np.asarray(g.tri_verts),process=True)
out=sys.argv[1]
env=box(-1,-1,-1,L-1.0,W+80,H+1)
allow=outer+box(L-0.02,-1,-1,L+3,W+1,H+1)+box(SC_X-60.5,W-15.0,-1,SC_X+60.5,W+80,H+1)   # the shell, the baffle seat's rim beyond L, the console
stray=(bottom^env)-allow
for piece in stray.decompose():
    v=np.asarray(piece.to_mesh().vert_properties)[:,:3]; print('  outside the shell before trimming: %.2f mm3 at X %.1f..%.1f Y %.1f..%.1f Z %.1f..%.1f'%(piece.volume(),*np.c_[v.min(0),v.max(0)].ravel()))
bottom=bottom^allow        # nothing inside may stand out through the shell (the baffle seat's rim is beyond L)
print('outside the shell and the console (should be 0): bottom %.3f mm3, top %.3f mm3'%(((bottom^env)-allow).volume(),((top^env)-outer).volume()))
for name,m in (('bottom',bottom),('top',top)):
    t=T(m)
    print(f'{name:7s} watertight {t.is_watertight} bodies {len(t.split(only_watertight=False))} vol {t.volume/1000:.1f} cm3 bounds {np.round(t.bounds,2).tolist()}')
    t.export(f'{out}/assembled-{name}.stl')                      # in the case frame, for checks
    p=t.copy()
    if name=='top': p.apply_transform(trimesh.transformations.rotation_matrix(np.pi,[1,0,0]))   # lid face on the bed
    p.apply_translation(-p.bounds[0]); p.export(f'{out}/kevin-front-case-{name}.stl')
# ---------------- reference bodies in the case frame, for checks and pictures
def pb(u0,v0,w0,u1,v1,w1): return trimesh.creation.box(bounds=[[PI_X+u0,PI_Y+v0,PI_ZT+w0],[PI_X+u1,PI_Y+v1,PI_ZT+w1]])
parts={'pcb':pb(0,0,-1.6,85,56,0),'usb2':pb(70.5,9.0-6.6,0,88.0,9.0+6.6,16),'usb3':pb(70.5,27.0-6.6,0,88.0,27.0+6.6,16),
       'eth':pb(67.0,45.75-8,0,88.0,45.75+8,13.5),'gpio':pb(7.1,50.0,0,57.9,55.0,8.5),'sd':pb(-2.5,22.0,-3.0,12.2,34.0,-1.6),
       'soc':pb(23.2,19.7,0,38.2,34.7,2.5),'usbc':pb(11.2-4.5,-1.5,0,11.2+4.5,6.0,3.2),'hdmi0':pb(26.0-3.6,-1.5,0,26.0+3.6,7.0,3.0),
       'hdmi1':pb(39.5-3.6,-1.5,0,39.5+3.6,7.0,3.0),'audio':pb(54.0-3.5,-2.5,0,54.0+3.5,12.0,6.0)}
relay=trimesh.util.concatenate([trimesh.creation.box(bounds=[[RX-25,RY-13,FLOOR+6],[RX+25,RY+13,FLOOR+7.6]]),
                                trimesh.creation.box(bounds=[[RX-12,RY-8,FLOOR+7.6],[RX+7,RY+7.5,FLOOR+23.5]]),
                                trimesh.creation.box(bounds=[[RX+12,RY-11,FLOOR+7.6],[RX+24,RY+11,FLOOR+18]])])
relay.export(f'{out}/ref-relay.stl')
fan=trimesh.creation.box(bounds=[[FAN[0]-20,FAN[1]-20,ZIN-10.5],[FAN[0]+20,FAN[1]+20,ZIN-0.05]]); fan.export(f'{out}/ref-fan.stl')
pickle.dump(dict(parts=parts,POSTS=POSTS,L=L,W=W,H=H,FAN=FAN,PI=(PI_X,PI_Y,PI_ZT),PI_HOLES=PI_HOLES,SLOT_X=SLOT_X,RIBBON=RIBBON,IDX0=IDX0,SC=(SC_X,SC_Y0,SC_Z0,SC_T),MC=MC,SC_BEZEL=SC_BEZEL,SC_NUT_Y=SC_NUT_Y,POWER_WIN=POWER_WIN,SEAM=SEAM,POWER=POWER,POWER_TIE=POWER_TIE),open(f'{out}/ref.pkl','wb'))
