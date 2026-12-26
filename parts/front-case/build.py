"""kevin front case: a Squirrelbrain-style clamshell for the Pi 4 and a 10 A relay module, for the corner in FRONT of
the V-Minion's cross piece (stem). The Pi stands right side up on four fixed posts, its USB and Ethernet sockets toward
the cable baffle, its GPIO header toward the front and its side ports toward the back. The case has no front wall: the
screen (Waveshare 4.3inch DSI LCD on its back plate, parts/screen-mount, under the front frame already printed for it)
closes the front, leaning back 25 degrees between the two side walls (the owner, 2026-12-26: a screen, but not hanging
off the front). Its foot is 0.6 mm behind the face of the Y idler.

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
L,W,H=138.0,104.0,60.0       # his length (139.5 with the baffle rim): it stops 5.5 short of the side leg. W is where his front face
                             # stands (the baffle is placed from it); from NOSE_Y forward this case has its own front
SEAM=29.16; FLOOR=4.0; LID=3.0; WALL=5.0
ZIN=H-LID
# his outer bevels at the baffle end, as planes n.p <= d in this frame (read from his BOTTOM and TOP):
END_PLANES=[((1,0,-1),L-9.5),         # 9.5 chamfer under the baffle end (it runs out over the first 9.5 mm of the nose)
            ((1,0,1),L+55.5)]         # 4.5 chamfer along its top edge
SLOT_W,SLOT_P=3.0,6.0
SLOT_X=[27.2+SLOT_P*i for i in range(15)]   # the rear case's fifteen slot positions (distances from the bed extrusion). Until
                                    # 2026-12-26 the lid's front chamfer had the same fifteen; the last twelve are now in the floor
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
IDY,IDX=73.0,IDX0                   # Y idler from Y 80, 5 proud of the bed extrusion. The wall steps out round it 7 behind its rear
                                    # face, so that the BOTTOM can stand 6 forward of its place beside the idler and then slide back
                                    # onto the corner plate's bolt heads. Until 2026-12-26 the step was 1 behind the idler (79), and
                                    # the BOTTOM could not be put on: tools/checks/case_on_frame.py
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
# ---- screen, set into the front. Screen frame as in parts/screen-mount/build.py: x to the viewer's right, y into the printer (the
# plate is y 0..6, the LCD in front of it), z up the plate.
TILT=25.0                           # degrees back from upright
SC_X=73.0                           # screen centre: the plate's edge is 0.5 clear of the head of the Y idler's upper M6 bolt (X 11)
SC_Y0=99.0                          # the back of the LCD's board is 1.7 in front of jumper plugs on the Pi's GPIO header (taken as
                                    # reaching 42 above the underside)
SC_Z0=34.0                          # as low as it goes with 1.1 mm of floor left under the plate and the LCD's lower screws
SC_T=6.0                            # plate thickness
SC_OUT=(61.5,-34.6,36.0,-14.34)     # the front frame: half width, bottom, top, face
SC_GAP=0.5                          # between the front frame and each side wall
SKIN=1.1                            # floor left under the plate's lower edge
NOSE_Y=79.0                         # from here forward (where the Y idler starts) both side walls are full height on the BOTTOM
SC_BEZEL=[(sx*56.5,sz*24.0) for sx in(-1,1) for sz in(-1,1)]   # the front frame's four countersunk M3, into hex nuts in blocks on the side walls
SC_NUT_LO=(7.8,10.8)                # lower pair, M3 x 25 (ends at y 10.7). The screw pulls the nut against the first face
SC_NUT_UP=(12.5,15.5)               # upper pair, M3 x 30 (ends at y 15.7): 5 further back, so the nut by the baffle is clear of the
                                    # baffle seat's upper front insert (with M3 x 25 there was 0.2 mm between them).
                                    # Both slots were 2.7 deep until 2026-12-26 (7.8..10.5 and 12.8..15.5): the lower grew at its
                                    # back; the upper at its front, as it has 1.2 mm of block behind it at the top
POWER=(25.0,39.0,95.0,105.0)        # power comes up through the floor at the front corner by the bed extrusion, in front of the Pi's
                                    # edge and behind the screen (the owner, 2026-12-25: 24 V and 5 V feeds in heavy silicone): an
                                    # oval 14 x 10, room for four 4.5 mm wires
POWER_TIE=(32.0,80.0)               # a tie-down bridge on the floor under the Pi, as the rear lid's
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
NUTS=[]; SLOTS=[]
def nut_slot(T,reach,what,af=5.8,h=3.0,up=0.0,down=0.0,flare=0.6,mouth=3.0,over=0.6,nut=(5.5,2.4),track='air'):
    """A slot for a hex nut that slides in on its flats, a corner leading, to a hex seat on the screw's line. (Until 2026-12-25
    a flat led, which stopped the nut 0.3 short of the hole.) T (3 x 4) places it: its x points from the seat out through the
    slot's mouth, `reach` away; its z is the screw's line, pointing the way the screw pulls the nut, so z = h is the face the
    nut is pulled against and z = 0 the face behind it. Over its last `mouth` mm the slot opens out: `flare` wider on each side,
    `up` past the pulled-against face and `down` past the other, and stays that size for `over` beyond the mouth.
    Until 2026-12-26 these slots were 2.4 to 2.7 deep with square edges, and the relay's started 1.4 above the floor: the same
    slots as the rear case's, which the owner printed and found obnoxious to get nuts into (issue #31)."""
    T=np.asarray(T,float); r=af/np.sqrt(3)
    g=unary_union([hexagon(r,0),sbox(0,-af/2,reach+over,af/2)])
    lead=Manifold.batch_hull([box(reach-mouth,-af/2,0,reach-mouth+0.01,af/2,h),box(reach-0.01,-af/2-flare,-down,reach+over,af/2+flare,h+up)])
    NUTS.append(dict(what=what,T=T,reach=reach,h=h,nut=nut,track=track))
    cut=(prism_z(g,0,h)+lead).transform(T); SLOTS.append(cut); return cut
def on_z(x,y,z,ang):
    """A slot whose screw comes from above: seat at x, y, the slot's lower face at z, opening toward `ang`."""
    c,s=np.cos(np.radians(ang)),np.sin(np.radians(ang)); return np.array([[c,-s,0,x],[s,c,0,y],[0,0,1,z]])

# ---------------- shell
ca,sa=np.cos(np.radians(TILT)),np.sin(np.radians(TILT))
MC=np.array([[-1,0,0,SC_X],[0,-ca,-sa,SC_Y0],[0,-sa,ca,SC_Z0]],float)          # screen frame -> case frame
def PC(y,z): return (SC_Y0-y*ca-z*sa, SC_Z0-y*sa+z*ca)                          # case (Y, Z) of a screen-frame (y, z)
def YP(Z,y=SC_T): return PC(y,(Z-SC_Z0+y*sa)/ca)[0]                             # case Y of the plane y = const at height Z (default: the plate's back)
def swap(poly):
    f=lambda ring:[(b_,a_) for a_,b_ in ring.coords]
    return unary_union([Polygon(f(q.exterior),[f(h) for h in q.interiors]) for q in getattr(poly,'geoms',[poly])])
LIP=PC(SC_OUT[3],SC_OUT[1]-0.3-1.6)  # front edge of the chin under the front frame: 0.3 clear of it, 1.6 thick
YF=LIP[0]+10.0                       # beyond the front
plan=Polygon([(0,0),(L,0),(L,YF),(0,YF)])
plan=plan.difference(sbox(SETX,-1,L+1,SET)).difference(sbox(-1,IDY,IDX,YF+1)).difference(sbox(LEG[0],-1,L+1,LEG[1]))
plan_hi=plan.difference(Polygon(CUT))
def stack(lo,hi): return prism_z(lo,-1,SEAM)+prism_z(hi,SEAM-0.001,H+1)
p_out=Polygon([(0,0),(LIP[0]-LIP[1],0),LIP,(YP(H,SC_OUT[3]),H),(0,H)])   # side view: floor, a 45 degree chamfer under the foot (as his
                                     # underside chamfer), the plane of the front frame's face, lid
t=3.0*np.sqrt(2)                     # 3 mm of wall along the chamfer
p_in =Polygon([(WALL,FLOOR),(YP(FLOOR),FLOOR),(YP(ZIN),ZIN),(WALL,ZIN)])   # the inside ends at the back of the screen's plate
outer=prism_x(p_out,-1,L+1)^stack(plan,plan_hi)^halfspace(*END_PLANES[1])
outer=(outer^halfspace(*END_PLANES[0]))+(outer^halfspace((1,-1,-1),END_PLANES[0][1]-NOSE_Y))
d_f=ca*SC_Y0+sa*SC_Z0-SC_OUT[3]      # the face plane: ca Y + sa Z = d_f
outer=outer^halfspace((1,ca,sa),L+d_f-1.5)^halfspace((-1,ca,sa),-IDX+d_f-1.5)   # 1.5 chamfers on the two upright front edges
inner=prism_x(p_in,-1,L+1)^stack(plan.buffer(-WALL,join_style=2),plan_hi.buffer(-WALL,join_style=2))
inner=inner^halfspace((1,0,-1),L-9.5-t)                    # 3 mm of wall along the chamfer under the baffle end, as his
hw=SC_OUT[0]+SC_GAP                  # the screen's space: between the side walls, in front of the plate's back, above the chin
cavity=box(-hw,-80.0,SC_OUT[1]-0.3,hw,SC_T,90.0).transform(MC)^halfspace((0,0,-1),-SKIN)
case=outer-inner-cavity
ROOF_Y=PC((SC_Z0+SC_OUT[2]*ca-H)/sa,SC_OUT[2])[0]          # where the plane of the front frame's top face comes down to the lid's top
case=case-box(SC_X-hw,ROOF_Y,ZIN-0.01,L-WALL-0.5,YF,H+40)      # the wedge on the plate's top edge fills this: between the side walls the
                                                           # lid's top stops at ROOF_Y

# ---------------- air: twelve slots through the floor under the screen's foot, at the rear case's slot positions (the first three
# positions are taken by the power opening). Air comes in under the screen, rises in front of the Pi and leaves through the lid fan.
for xc in SLOT_X[3:]: case=case-prism_z(stadium(xc,97.5+SLOT_W/2,xc,105.0-SLOT_W/2,SLOT_W/2),-1,FLOOR+1)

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
case=case+box(L-5.5,GLAND_Y-21,GLAND_Z-17,L-WALL+0.01,GLAND_Y+21,GLAND_Z+17)-cavity
case=case-prism_x(seat,L-1.5,L+3)
holes=cyl_x(GLAND_Y,GLAND_Z,L-6.5,L+3,11.0)+Manifold.cylinder(3.0,14.0,11.0,SEG).rotate([0,90,0]).translate([L-5.51,GLAND_Y,GLAND_Z])
for sy in(-16,16):
    for sz in(-16,16): holes=holes+cyl_x(GLAND_Y+sy,GLAND_Z+sz,L-6.5,L+3,2.0)
case=case-holes
# (Until 2026-12-26 a flat notch at the seam beside the gland, 18 x 3.2: drawn as the way out for the screen's DSI ribbon when the screen
# was to stand outside the case. The ribbon stays inside now, so the notch is gone.)

# ---------------- cable opening toward the rear case, opposite the rear lid's half-moon
from shapely.geometry import Point
moon=unary_union([sbox(MOON[0],-2,MOON[1],MOON[2]),Point((MOON[0]+MOON[1])/2,MOON[2]).buffer(MOON[3],96)])
case=case-prism_z(moon,SEAM,H+1)

# ---------------- frame: M5 into T-nuts (heads inside) and clearance for the frame's own bolt heads
for x,i in M5_STEM: case=case-cyl_y(x,T_SLOTS[i],-1,12,2.75)-cyl_y(x,T_SLOTS[i],3.0,12,4.8)
for y,i in M5_BASE: case=case-cyl_x(y,T_SLOTS[i],-1,12,2.75)-cyl_x(y,T_SLOTS[i],3.0,12,4.8)
for x,i in PLATE_BOLTS: case=case-cyl_y(x,T_SLOTS[i],SET-1,SET+WALL+1,6.0)
for y,i in IDLER_BOLTS:
    c_=cyl_x(y,T_SLOTS[i],IDX-1,IDX+WALL+0.3,6.0); case=case-c_; holes=holes+c_

# ---------------- split: the two frame-side walls and the diagonal are full height on the BOTTOM
FULL_X1=123.0                        # where the BOTTOM's full-height wall on the cross piece ends
full_plan=unary_union([sbox(MOON[1],0,FULL_X1,SET+WALL),sbox(0,38+WALL,IDX+WALL,NOSE_Y)])   # each stops short of the frame-bolt hole in the upper slot, so no lip is left over it   # the stem-side wall is the BOTTOM's only past the half-moon; the short piece before it hangs from the lid, as his
low=box(-5,-5,-5,L+10,YF+10,SEAM)
def nose(g): return box(-5,NOSE_Y-g,SEAM-0.01,L+10,YF+10,H+40)     # everything from NOSE_Y forward is the BOTTOM's, to the top
bottom=case^(low+prism_z(full_plan,SEAM-0.01,ZIN)+nose(0))
top=case-(low+prism_z(full_plan.buffer(CL,join_style=2),SEAM-0.01,ZIN)+nose(CL))
top=top+box(SC_X-hw+1.0,ROOF_Y-2.0,ZIN-5.0,L-WALL-1.0,ROOF_Y,ZIN+0.01)   # a rib 2 x 5 under the lid's free front edge
top=top-box(L-WALL-0.6,ROOF_Y+0.3,SEAM-1,L-WALL+1.5,NOSE_Y,ZIN)            # the lid's end wall is 1.5 thinner (and without the pad behind
                                                                          # the baffle seat) beside the screen's upper block

# The corner plate's upper bolts (X 130, Z 45 and 75) stand 9 off the cross piece, over the lid's wall, and the lid can only come
# off upward: the nose and the screen are in front of it. So the lid has no wall and no top there: a notch through its whole
# height from the end of the BOTTOM's full-height wall to 0.6 past the heads, 1 deeper than the wall. The 2.4 mm left at the
# corner closes the end face. (Until 2026-12-26 the lid had a closed 12 mm hole over the lower head, as his: that head held
# the lid down from 2 mm of lift and the one above it from 11 mm. Issue #28. The rear lid has the owner's cable cutout there.)
NOTCH=(FULL_X1-1.0,PLATE_BOLTS[-1][0]+5.6,SET+WALL+1.0)        # X from, X to, Y to
top=top-box(NOTCH[0],-5,SEAM-1,NOTCH[1],NOTCH[2],H+5)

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
        bottom=bottom-cyl(x,y,15.0,SEAM+1,1.7)-nut_slot(on_z(x,y,SEAM-4.0-3.0,ang),4.5,'lid '+n,up=0.8,down=0.8)   # the face the nut is pulled against stays 4.0 under the seam
        top=top+((blk-box(-500,-500,-5,500,500,SEAM+0.2))^outer)
        top=top-cyl(x,y,SEAM-1,H+1,1.7)-cyl(x,y,ZIN-0.01,H+1,3.1)   # the head sits on the block, flush with the lid's top
        continue
    bottom=bottom+lid_boss(x,y,ang,back,z0)
    bottom=bottom-cyl(x,y,48.5,ZIN+1,1.7)-nut_slot(on_z(x,y,50.1,ang),4.5,'lid '+n,up=0.8,down=0.8)             # and here at 53.1, where it was
    top=top-lid_boss(x,y,ang,back,z0,grow=0.3)-cyl(x,y,ZIN-1,H+1,1.7)-Manifold.cylinder(1.6,1.7,3.3,SEG).translate([x,y,H-1.6+0.01])
# ---------------- screen: four blocks on the side walls for the front frame's M3 x 25. Their faces are the plane of the plate's back.
# Lower pair: on the floor in the front corners, nut pushed in sideways from the middle of the open front. Upper pair: corbels under
# the lid's level from just in front of the lid's edge, nut dropped in from the block's top; the wedge on the plate's top edge covers
# the slots. The one by the baffle hangs back past NOSE_Y beside the lid's wall, its underside rising 45 degrees that way too, clear
# of the baffle's hole.
def rest(x0,x1,z0,z1,yb): return prism_x(Polygon([(yb,z0),(YP(z0),z0),(YP(z1),z1),(yb,z1)]),x0,x1)
XL,XR=SC_X-hw,L-WALL                 # the side walls' inner faces behind the plate: 11 and 133
blocks=rest(XL-0.01,XL+12.0,FLOOR-0.01,16.0,96.5)+rest(XR-9.0,XR+0.01,FLOOR-0.01,16.0,96.5)
blocks=blocks+(rest(XL-0.01,XL+11.0,30.0,ZIN-0.3,ROOF_Y+0.5)^halfspace((1,0,-1),XL+11.0-44.0))
blocks=blocks+((rest(XR-8.0,XR+1.5,30.0,ZIN-0.3,ROOF_Y+0.5)^halfspace((-1,0,-1),-(XR-8.0)-44.0)^halfspace((0,-1,-1),-(NOSE_Y+36.0)))
               -box(XR+1.3,0,SEAM,XR+3,NOSE_Y,H))   # behind NOSE_Y that wall is the lid's: it is 1.5 thinner beside this block, so
                                                    # that 1.9 mm of the block is left outside the nut (0.4 without)
bottom=bottom+blocks-holes
def on_screen(x,z,ny,out):
    """A slot in a screen block, in the screen's frame: the screw comes from the front, so the nut is pulled toward -y, against
    y = ny[0]. `out` is the way the slot opens."""
    zz=np.array([0.0,-1.0,0.0]); xx=np.array(out,float); t=np.c_[xx,np.cross(zz,xx),zz,[x,ny[1],z]]
    return np.c_[MC[:,:3]@t[:,:3],MC[:,:3]@t[:,3]+MC[:,3]]
for x,z in SC_BEZEL:
    sg=1.0 if x>0 else -1.0; lower=z<0; ny=SC_NUT_LO if lower else SC_NUT_UP; side='idler' if x>0 else 'baffle'
    hole=Manifold.cylinder((16.4 if not lower else 11.4)-(SC_T-1),1.7,1.7,SEG).rotate([-90,0,0]).translate([x,SC_T-1,z]).transform(MC)
    if lower: cut=nut_slot(on_screen(x,z,ny,(-sg,0,0)),6.5 if x>0 else 5.5,'screen lower, '+side,h=ny[1]-ny[0],down=0.5)
    # the lower blocks' inner faces are 6.5 and 5.5 from the screws. Their backs are close behind the slot, so it opens 0.5 that way
    else: cut=nut_slot(on_screen(x,z,ny,(0,0,1)),7.0,'screen upper, '+side,h=ny[1]-ny[0],up=0.8,flare=0.4,over=2.4)
    # the upper slots come out through the blocks' level tops, 7.0 to 8.4 up the slot from the screw. They open toward the front
    # only: at the top there is 1.2 mm of block behind them. 0.4 wider each side, not 0.6: the block by the baffle has 1.6 beside the nut
    bottom=bottom-hole-cut
print('screen nut slots x the baffle seat\'s holes (should be 0): %.3f mm3'%sum((c^holes).volume() for c in SLOTS[-4:]))
# power: up through the floor in front of the Pi's edge, tied down under the Pi
x0,x1,y0,y1=POWER; rr_=(y1-y0)/2; oval=stadium(x0+rr_,(y0+y1)/2,x1-rr_,(y0+y1)/2,rr_)
bottom=bottom-prism_z(oval,-1,FLOOR+1)
for z0,z1,a_,b_ in((-0.01,0.8,0.8,0.0),(FLOOR-0.8,FLOOR+0.01,0.0,0.8)):     # 0.8 chamfer on both edges, for the silicone
    bottom=bottom-Manifold.batch_hull([prism_z(oval.buffer(a_),z0,z0+0.001),prism_z(oval.buffer(b_),z1-0.001,z1)])
tx,ty=POWER_TIE
bottom=bottom+box(tx-2.0,ty-4.3,FLOOR+2.2,tx+2.0,ty+4.3,FLOOR+3.8)+box(tx-2.0,ty-4.3,FLOOR-0.01,tx+2.0,ty-2.3,FLOOR+3.8)+box(tx-2.0,ty+2.3,FLOOR-0.01,tx+2.0,ty+4.3,FLOOR+3.8)
# Raspberry Pi: four posts, each a 9 x 9 pillar with a 6 mm boss 3 tall under the board (the Pi's keep-out round its
# holes is 6 mm), an M2.5 screw from above and an M2.5 hex nut in a slot under the pillar's shoulder
PI_ZB=PI_ZT-1.6
for (u,v),ang in zip(PI_HOLES,(-90,180,-90,-90)):
    x,y=PI_X+u,PI_Y+v
    bottom=bottom+((box(x-4.5,y-4.5,FLOOR-0.01,x+4.5,y+4.5,PI_ZB-3.0)+cyl(x,y,PI_ZB-3.01,PI_ZB,3.0))^outer)   # kept inside the shell: the
                                                                    # front pair stand where the underside chamfer comes in
    bottom=bottom-cyl(x,y,PI_ZB-10.0,PI_ZB+1,1.45)-nut_slot(on_z(x,y,PI_ZB-3.0-1.2-2.6,ang),4.5,'Pi (%g, %g)'%(u,v),af=5.3,h=2.6,up=0.4,down=0.8,flare=0.4,mouth=2.0,over=1.0,nut=(5.0,2.0))
    # an M2.5 nut is 5.0 across flats and 2.0 thick. The roof stays 1.2 thick under the pillar's shoulder; the mouth opens less
    # than the M3 slots', as the pillar has 1.85 mm beside the nut
# relay (24 V DC, so no divider): 45 x 20 M3 pattern, board 50 x 26, 6 mm standoffs 10 x 10 with nut slots
RX,RY=85.0,SET+WALL+2+13.0
for sx in(-1,1):
    for sy in(-1,1):
        x,y=RX+sx*22.5,RY+sy*10.0
        bottom=bottom+box(x-5,y-5,FLOOR-0.01,x+5,y+5,FLOOR+6)
        bottom=bottom-cyl(x,y,FLOOR-2.5,FLOOR+7,1.7)-nut_slot(on_z(x,y,FLOOR,90 if sy<0 else -90),5.0,'relay (%+g, %+g)'%(sx*22.5,sy*10.0),up=1.0,track='floor')
        # the nuts go in from between the posts (lid post B stands 1.3 from the end of the one nearest it), along the case's
        # floor, which is the slot's floor: until 2026-12-26 the slot started 1.4 above it. The hole runs 2.5 into the floor for
        # the end of an M3 x 8

def T(m):
    g=m.to_mesh(); return trimesh.Trimesh(np.asarray(g.vert_properties)[:,:3],np.asarray(g.tri_verts),process=True)
out=sys.argv[1]
env=box(-1,-1,-1,L-1.0,YF,H+1)
allow=outer+box(L-0.02,-1,-1,L+3,YF,H+1)   # the shell and the baffle seat's rim beyond L
stray=(bottom^env)-allow
for piece in stray.decompose():
    v=np.asarray(piece.to_mesh().vert_properties)[:,:3]; print('  outside the shell before trimming: %.2f mm3 at X %.1f..%.1f Y %.1f..%.1f Z %.1f..%.1f'%(piece.volume(),*np.c_[v.min(0),v.max(0)].ravel()))
bottom=bottom^allow        # nothing inside may stand out through the shell (the baffle seat's rim is beyond L)
print('outside the shell (should be 0): bottom %.3f mm3, top %.3f mm3'%(((bottom^env)-allow).volume(),((top^env)-outer).volume()))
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
pickle.dump(dict(parts=parts,POSTS=POSTS,L=L,W=W,H=H,FAN=FAN,PI=(PI_X,PI_Y,PI_ZT),PI_HOLES=PI_HOLES,SLOT_X=SLOT_X,IDX0=IDX0,SC=(SC_X,SC_Y0,SC_Z0,SC_T),TILT=TILT,MC=MC,SC_OUT=SC_OUT,SC_GAP=SC_GAP,SKIN=SKIN,ROOF_Y=ROOF_Y,NOSE_Y=NOSE_Y,LIP=LIP,SC_BEZEL=SC_BEZEL,SC_NUT_LO=SC_NUT_LO,SC_NUT_UP=SC_NUT_UP,SEAM=SEAM,POWER=POWER,POWER_TIE=POWER_TIE,NUTS=NUTS,FLOOR=FLOOR,NOTCH=NOTCH),open(f'{out}/ref.pkl','wb'))
