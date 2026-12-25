"""kevin front case v4: a Squirrelbrain-style clamshell for the Pi 4 (on Squirrelbrain's own Pi4_MOUNT, unmodified,
tray down) and a 10 A relay module, for the corner in FRONT of the V-Minion's cross piece (stem).

Profile, walls, chamfers, Pi opening and gland seat are measured from Squirrelbrain's V-Minion
electronics enclosure (Printables 303376, CC BY-NC-SA 4.0). The frame it bolts to is measured from his full machine
model (Printables 310673, "RatRig_V-Minion with SB Mods 301223.step"); the front corner is the mirror image of the
rear one his case sits in, except that the Y idler starts 80 mm forward of the stem.

Frame (right-handed): X from the bed extrusion's side face (X=0) outward along the stem. Y from the stem's front
face (Y=0) toward the printer's front; the Pi wall is the face at Y=W. Z up from the extrusions' underside.
usage: build.py outdir [Pi4_MOUNT.stl]   (the STL only adds reference bodies for checking; it is not needed to build)
"""
import sys, pickle, numpy as np, trimesh
from manifold3d import Manifold, CrossSection
from shapely.geometry import Polygon, box as sbox, LineString
from shapely.geometry.polygon import orient
from shapely.ops import unary_union
from shapely import affinity
SEG=64
# ---- Squirrelbrain's profile
L,W,H=138.0,104.0,60.0       # his length (139.5 with the baffle rim): it stops 5.5 short of the side leg
SEAM=29.16; FLOOR=4.0; LID=3.0; WALL=5.0
CT=12.17; CB=14.67                  # lid chamfer and underside chamfer on the Pi side (his lid's vent slots are left out: see FAN)
LEDGE,LINTEL,LW=20.5,44.2,11.0      # the Pi mount's wall stands on the ledge, under the lintel; both 11 deep
ZIN=H-LID
VC=11.17                            # 45 degree bevel on the Pi / baffle corner
# his other outer bevels at the baffle end, as planes n.p <= d in this frame (read from his BOTTOM and TOP):
END_PLANES=[((1,0,-1),L-9.5),         # 9.5 chamfer under the baffle end
            ((1,0,1),L+55.5),         # 4.5 chamfer along its top edge
            ((1,2,-1),313.27-138.0+L),# lower corner facet between the Pi side's underside chamfer and the corner bevel
            ((1,2,1),375.78-138.0+L)] # upper corner facet
X0=5.85                             # Pi mount: case X = X0 + local y
XC=X0+(5.0+119.3)/2                 # centre of the Pi opening along the case (the mount's wall runs from local 5 to 119.3)
# the corner by the Y idler: the baffle corner's bevel and two facets, mirrored about the opening's centre, so the Pi
# face ends the same way on both sides of the opening (1.38 mm of face beside it). The end wall is set back 6 for the
# idler, so the bevel comes out 3.17 deep where his own corner there, with the wall 6 further out, has 4.67.
IDLER_PLANES=[((-1,1,0),L+W-VC-2*XC),((-1,2,-1),313.27-138.0+L-2*XC),((-1,2,1),375.78-138.0+L-2*XC)]
LIP=(6.0,10.3,34.14,51.48)          # the mount's key lip above its wall: local x and y ranges
GLAND_Y,GLAND_Z=W-37.0,32.5         # his gland sits 37 from the Pi face, on the Pi's USB sockets
# ---- frame, from his full model (case frame)
T_SLOTS=(15.0,45.0)                 # 3060 slot centres
CUT=[(0,0),(37.5,0),(36,1.5),(36,8.5),(33.41,8.5),(8,33.91),(8,36.5),(1.5,36.5),(0,38)]
                                    # his lid's outline round the cast corner bracket (legs 35.5 long, 7.5 thick): it follows
                                    # the bracket above the seam; below the seam the corner stays square, as his
SETX,SET=54.0,4.0                   # corner plate on the stem's face from X 55, 3 thick: wall stands 4 off (as his)
PLATE_BOLTS=[(70.0,0),(100.0,0),(130.0,0),(130.0,1)]   # M6 heads on that plate, reaching 9 from the stem
IDY,IDX=79.0,6.0                    # Y idler from Y 80, 5 proud of the bed extrusion
IDLER_BOLTS=[(90.0,0),(90.0,1)]     # its M6 heads, reaching 11 from the bed extrusion
M5_STEM=[(41.0,0)]                  # M5 into the stem's lower slot, where his is
M5_BASE=[(23.0,0),(70.0,0)]         # two into the bed extrusion's lower slot (his: 23 and 93; the idler is in the way of 93)
#   # M5 into the bed extrusion (his: two, lower slot)
LEG=(min(143.5,L),31.5)             # side leg: X from 145, Y to 30 (20 tall). Only a case longer than his has to step back round it
MOON=(47.5,63.5,6.98,8.0)           # cable opening matching the rear lid's: slot X 47.5..63.5 in the stem-side wall, open
                                    # from the seam up, and a half-round r 8 in the lid centred 6.98 in (his lid, mirrored)
FAN=(88.0,31.0); FAN_PITCH=32.0    # 40 x 40 x 10 exhaust fan (5 V, off the Pi's supply) under a honeycomb grille in the lid, at the
                                    # back over the relay. Air comes in through the floor honeycomb, up through the holes in the
                                    # mount's tray onto the Pi's component side, and out at the back. The lid has no vent slots over
                                    # the Pi: they would let air run under the lid straight to the fan (the owner, 2026-12-25)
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
    g=unary_union([affinity.rotate(hexagon(r,30),ang,origin=(0,0)),affinity.rotate(sbox(0,-af/2,reach,af/2),ang,origin=(0,0))])
    return prism_z(affinity.translate(g,x,y),z,z+h)

# ---------------- shell
plan=Polygon([(0,0),(L,0),(L,W-VC),(L-VC,W),(0,W)])
plan=plan.difference(sbox(SETX,-1,L+1,SET)).difference(sbox(-1,IDY,IDX,W+1)).difference(sbox(LEG[0],-1,L+1,LEG[1]))
plan_hi=plan.difference(Polygon(CUT))
def stack(lo,hi): return prism_z(lo,-1,SEAM)+prism_z(hi,SEAM-0.001,H+1)
p_out=Polygon([(0,0),(W-CB,0),(W,CB),(W,H-CT),(W-CT,H),(0,H)])
p_in =Polygon([(WALL,FLOOR),(W-16,FLOOR),(W-16,10),(W-LW,15),(W-LW,50),(W-18,ZIN),(WALL,ZIN)])
outer=prism_x(p_out,-1,L+1)^stack(plan,plan_hi)
for n,d in END_PLANES+IDLER_PLANES: outer=outer^halfspace(n,d)
inner=prism_x(p_in,-1,L+1)^stack(plan.buffer(-WALL,join_style=2),plan_hi.buffer(-WALL,join_style=2))
inner=inner^halfspace((1,0,-1),L-9.5-3.0*np.sqrt(2))      # 3 mm of wall along the chamfer under the baffle end, as his
case=outer-inner

# ---------------- Pi mount opening: the wall's own outline (key lip left off) + 0.3, standing on the ledge
# outline of the Pi4_MOUNT's wall seen from outside (local y, z), measured from his part; the key lip is left off
wall_o=Polygon([(9.31,0),(5,4.31),(5,20.99),(7.41,23.4),(116.89,23.4),(119.3,20.99),(119.3,4.31),(114.99,0)])
op=affinity.translate(wall_o.buffer(0.3,join_style=2),X0,LEDGE).intersection(sbox(0,LEDGE,L,LINTEL))
case=case-Manifold.extrude(cs(op),LW+1.02).transform(np.array([[1,0,0,0],[0,0,-1,W+1.0],[0,1,0,0]],float))
case=case-box(X0+LIP[2]-0.4,W+5-LIP[1]-0.4,LINTEL-0.01,X0+LIP[3]+0.4,W+5-LIP[0]+0.2,LINTEL+2.2)   # key lip pocket, 0.8 skin outside
case=case-box(X0+78.5,W-LW-0.01,17.0,X0+99.5,W-6.6,LEDGE+0.01)        # relief under the USB sockets (1.6 below the tray)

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
# flat notch at the seam beside the gland: the DSI ribbon and thin wires are laid in before the lid goes on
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

# ---------------- floor: honeycomb intake under the Pi tray
cells=[]; px=6.2; py=px*np.sqrt(3)/2
for j in range(0,8):
    for i in range(-1,12):
        cx=24+i*px+(px/2 if j%2 else 0); cy=W-50+j*py
        if 22<=cx<=76 and W-50<=cy<=W-20: cells.append(affinity.translate(hexagon(2.5/np.cos(np.pi/6),30),cx,cy))
case=case-prism_z(unary_union(cells),-1,FLOOR+1)

# ---------------- split: the two frame-side walls and the diagonal are full height on the BOTTOM
full_plan=unary_union([sbox(MOON[1],0,123.0,SET+WALL),sbox(0,38+WALL,IDX+WALL,IDY)])   # each stops short of the frame-bolt hole in the upper slot, so no lip is left over it   # the stem-side wall is the BOTTOM's only past the half-moon; the short piece before it hangs from the lid, as his
low=box(-5,-5,-5,L+10,W+10,SEAM)
bottom=case^(low+prism_z(full_plan,SEAM-0.01,ZIN))
top=case-(low+prism_z(full_plan.buffer(CL,join_style=2),SEAM-0.01,ZIN))

# ---------------- BOTTOM fittings
POSTS={'A':(7.25,56.0,0,4.25),'B':(117.5,SET+WALL+4.25,90,4.75),'E':(L-9.0,40.0,180,4.75)}      # three lid screws, as his
for n,(x,y,ang,r) in POSTS.items(): bottom=bottom+cyl(x,y,FLOOR-0.01,ZIN,r)
for n,(x,y,ang,r) in POSTS.items():
    bottom=bottom-cyl(x,y,48.5,ZIN+1,1.7)-nut_trap(x,y,50.4,ang,7.0)
    top=top-cyl(x,y,SEAM-0.01,ZIN+0.01,r+0.3)-cyl(x,y,ZIN-1,H+1,1.7)-Manifold.cylinder(1.6,1.7,3.3,SEG).translate([x,y,H-1.6+0.01])
# tray rests under the mount's two far lugs (local 63.8, 13.3 and 63.8, 71.3); a fence behind each stops the tray
# being pushed in when a plug goes into the side ports
YL=W+5-63.8; YT=W+5-67.1
for yl in(13.3,71.3):
    x=X0+yl
    bottom=bottom+cyl(x,YL,FLOOR-0.01,LEDGE,4.0)+box(x-4,YT-3.0,FLOOR-0.01,x+4,YL,LEDGE)+box(x-4,YT-3.0,LEDGE-0.01,x+4,YT-0.3,LEDGE+3.0)
# relay (24 V DC, so no divider): 45 x 20 M3 pattern, board 50 x 26, 6 mm standoffs with nut slots
RX,RY=85.0,SET+WALL+2+13.0
for sx in(-1,1):
    for sy in(-1,1):
        x,y=RX+sx*22.5,RY+sy*10.0
        bottom=bottom+box(x-4,y-4,FLOOR-0.01,x+4,y+4,FLOOR+6)
        bottom=bottom-cyl(x,y,FLOOR-1.0,FLOOR+7,1.7)-nut_trap(x,y,FLOOR+1.4,0 if sx>0 else 180,5.0,h=2.6)

def T(m):
    g=m.to_mesh(); return trimesh.Trimesh(np.asarray(g.vert_properties)[:,:3],np.asarray(g.tri_verts),process=True)
out=sys.argv[1]
for name,m in (('bottom',bottom),('top',top)):
    t=T(m)
    print(f'{name:7s} watertight {t.is_watertight} bodies {len(t.split(only_watertight=False))} vol {t.volume/1000:.1f} cm3 bounds {np.round(t.bounds,2).tolist()}')
    t.export(f'{out}/assembled-{name}.stl')                      # in the case frame, for checks
    p=t.copy()
    if name=='top': p.apply_transform(trimesh.transformations.rotation_matrix(np.pi,[1,0,0]))   # lid face on the bed
    p.apply_translation(-p.bounds[0]); p.export(f'{out}/kevin-front-case-{name}.stl')
if len(sys.argv)<3: sys.exit()
# ---------------- reference bodies in the case frame
pi=trimesh.load(sys.argv[2]); M=np.array([[0,1,0,X0],[-1,0,0,W+5],[0,0,1,LEDGE],[0,0,0,1]],float)
pm=pi.copy(); pm.apply_transform(M); pm.export(f'{out}/ref-pi-mount.stl')
def lb(x0,y0,z0,x1,y1,z1):
    b=trimesh.creation.box(bounds=[[x0,y0,z0],[x1,y1,z1]]); b.apply_transform(M); return b
ZP=14.38
parts={'pcb':lb(11.3,9.8,ZP,67.3,94.8,ZP+1.6),'usb2':lb(20.3-6.6,80.3,ZP-16,20.3+6.6,97.8,ZP),'usb3':lb(38.3-6.6,80.3,ZP-16,38.3+6.6,97.8,ZP),
       'eth':lb(57.05-8,76.8,ZP-13.5,57.05+8,97.8,ZP),'gpio':lb(61.3,16.9,ZP-8.5,66.3,67.7,ZP),'sd':lb(33.3,7.3,ZP+1.6,45.3,22.0,ZP+3.0),
       'soc':lb(31,33,ZP-2.5,46,48,ZP)}
relay=trimesh.util.concatenate([trimesh.creation.box(bounds=[[RX-25,RY-13,FLOOR+6],[RX+25,RY+13,FLOOR+7.6]]),
                                trimesh.creation.box(bounds=[[RX-12,RY-8,FLOOR+7.6],[RX+7,RY+7.5,FLOOR+23.5]]),
                                trimesh.creation.box(bounds=[[RX+12,RY-11,FLOOR+7.6],[RX+24,RY+11,FLOOR+18]])])
relay.export(f'{out}/ref-relay.stl')
fan=trimesh.creation.box(bounds=[[FAN[0]-20,FAN[1]-20,ZIN-10.5],[FAN[0]+20,FAN[1]+20,ZIN-0.05]]); fan.export(f'{out}/ref-fan.stl')
pickle.dump(dict(parts=parts,M=M,POSTS=POSTS,L=L,W=W,H=H,FAN=FAN),open(f'{out}/ref.pkl','wb'))
