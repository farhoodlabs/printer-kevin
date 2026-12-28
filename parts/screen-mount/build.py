"""kevin screen plate: the back plate of the Waveshare 4.3inch DSI LCD. It closes the open front of the front case
(parts/front-case), leaning back 25 degrees between the case's two side walls. The LCD's four standoffs screw to the
plate from behind (M2.5 x 6, heads recessed); the front frame (bezel) printed earlier for this screen sits on its rim;
four M3 x 25 countersunk screws go in from the front through the bezel and the plate into hex nuts in four blocks on
the case's side walls. A wedge along the plate's top edge carries the plane of the bezel's top face back down to the
lid, whose top stops against it.

Until 2026-12-26 the plate lay at 45 degrees on a console in front of the case; before that three separate mounts
were drawn and dropped (two brackets on the case, an arm on the Y idler's bolts): see the README.

Coordinates. Case frame as parts/front-case/build.py: X from the bed extrusion outward, Y from the cross piece toward
the printer's front, Z up. Screen frame as the front frame's own script: x to the viewer's right, y into the printer
(the plate is y 0..6, the LCD in front of it at y < 0), z up the plate; the DSI connector is at -x. Screen frame ->
case frame, with ca, sa the cosine and sine of the tilt: X = XC - x, Y = Y0 - y ca - z sa, Z = Z0 - y sa + z ca.
usage: build.py outdir
"""
import sys, numpy as np, trimesh
from manifold3d import Manifold, CrossSection
from shapely.geometry import Polygon, Point, box as sbox
from shapely.geometry.polygon import orient
from shapely.ops import unary_union
from shapely import affinity
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from print_hold import export_held

SEG=64
# ---- the front case (the same numbers as parts/front-case/build.py)
L,H,WALL,LID=138.0,60.0,5.0,3.0       # length, height, wall, lid thickness
NOSE_Y=79.0                           # the lid's end wall reaches this far forward
ZIN=H-LID
# ---- where the screen sits
TILT=25.0                             # degrees back from upright
XC=73.0                               # the plate's edge is 0.5 clear of the head of the Y idler's upper M6 bolt (X 11)
Y0=99.0                               # the back of the LCD's board 1.7 in front of jumper plugs on the Pi's GPIO header
Z0=34.0                               # as low as it goes with 1.1 mm of floor under the plate
SKIN=1.1
ca,sa=np.cos(np.radians(TILT)),np.sin(np.radians(TILT))
M=np.array([[-1,0,0,XC],[0,-ca,-sa,Y0],[0,-sa,ca,Z0]],float)
def P(y,z): return (Y0-y*ca-z*sa, Z0-y*sa+z*ca)          # case (Y, Z) of a screen-frame (y, z)
def YP(Z,y): return P(y,(Z-Z0+y*sa)/ca)[0]               # case Y of the plane y = const at height Z
# ---- the screen and its bezel (Waveshare's model and the front frame's script)
OUT=(61.5,-34.6,36.0,3.0)             # bezel outline: half width, bottom, top, corner chamfer
LCD_HOLES=[(sx*49.65,sz*30.90) for sx in(-1,1) for sz in(-1,1)]   # M2.5 standoffs, 4 tall
BEZEL=[(sx*56.5,sz*24.0) for sx in(-1,1) for sz in(-1,1)]         # the bezel's four M3 countersunk screws
BEZEL_FRONT=-14.34                    # the bezel's face: an M3 x 25 flat head ends at y 10.7
DSI=(-52.0,-47.2,11.2,1.68)           # connector: x range, half length along z, how far it stands behind the plate's face
T=6.0                                 # plate thickness
NUT_Y=(7.8,10.5)                      # the case's lower nuts (M3 x 25); the upper pair are M3 x 30, nuts at y 12.8..15.5

def cs(poly):
    out=[]
    for p in getattr(poly,'geoms',[poly]):
        p=orient(p,1.0); out.append(np.asarray(p.exterior.coords)[:-1]); out+=[np.asarray(h.coords)[:-1] for h in p.interiors]
    return CrossSection(out)
def swap(poly):
    """(a, b) -> (b, a) for every ring of a polygon or multipolygon."""
    f=lambda ring:[(b,a) for a,b in ring.coords]
    return unary_union([Polygon(f(p.exterior),[f(h) for h in p.interiors]) for p in getattr(poly,'geoms',[poly])])
def prism_x(poly_yz,x0,x1): return Manifold.extrude(cs(poly_yz),x1-x0).transform(np.array([[0,0,1,x0],[1,0,0,0],[0,1,0,0]],float))
def prism_y(poly_xz,y0,y1): return Manifold.extrude(cs(swap(poly_xz)),y1-y0).transform(np.array([[0,1,0,0],[0,0,1,y0],[1,0,0,0]],float))
def cyl_y(x,z,y0,y1,r): return Manifold.cylinder(y1-y0,r,r,SEG).rotate([-90,0,0]).translate([x,y0,z])
def box(x0,y0,z0,x1,y1,z1): return Manifold.cube([x1-x0,y1-y0,z1-z0]).translate([x0,y0,z0])
def hexagon(r,rot=0): return Polygon([(r*np.cos(np.radians(rot+60*i)),r*np.sin(np.radians(rot+60*i))) for i in range(6)])
def chamf(x0,z0,x1,z1,c): return Polygon([(x0+c,z0),(x1-c,z0),(x1,z0+c),(x1,z1-c),(x1-c,z1),(x0+c,z1),(x0,z1-c),(x0,z0+c)])
def halfspace(n,d):
    n=np.array(n,float); z=n/np.linalg.norm(n); x=np.cross([0,0,1.0],z)
    x=np.array([1.0,0,0]) if np.linalg.norm(x)<1e-9 else x/np.linalg.norm(x); y=np.cross(z,x)
    return Manifold.cube([2000,2000,1000]).translate([-1000,-1000,-1000]).transform(np.c_[x,y,z,z*d/np.linalg.norm(n)])

# ---------------- plate (screen frame)
w,zb,zt,c=OUT
rim=chamf(-w,zb,w,zt,c).difference(sbox(-52.4,zb-1,52.4,-34.05))      # the LCD's touch flex wraps round its bottom edge there
window=chamf(-45.5,-26.0,45.5,26.0,8.0)                                # wider than the old mount's four windows together
notch=sbox(DSI[0]-1.0,-DSI[2]-0.6,-45.4,DSI[2]+0.6)                    # round the DSI connector, open to the window: the
                                                                       # ribbon leaves backward and turns inward
plugs=sbox(45.4,-8.0,51.0,14.0)                                        # the same on the other side, open to the window, where
                                                                       # jumper plugs stand on the first pins of the Pi's GPIO header
plate=prism_y(rim.difference(window).difference(notch).difference(plugs),0,T)
for x,z in LCD_HOLES:
    head=Point(x,z).buffer(2.75,32)
    if z<0: head=unary_union([head,sbox(x-2.75,z-6,x+2.75,z)])        # 0.4 from the bottom edge: the pocket opens through it
    plate=plate-cyl_y(x,z,-1,T+1,1.45)-prism_y(head,3.0,T+1)
for x,z in BEZEL: plate=plate-cyl_y(x,z,-1,T+1,1.7)

# ---------------- in the case: the wedge on the top edge, and the lower back edge cut level
Minv=np.linalg.inv(np.vstack([M,[0,0,0,1]]))[:3]
zt=OUT[2]; ROOF_Y=P((Z0+zt*ca-H)/sa,zt)[0]               # where the plane of the bezel's top face meets the lid's top (Z = H)
ya=ROOF_Y+0.25; roofZ=lambda Y: P((Y0-zt*sa-Y)/ca,zt)[1]
wedge=prism_x(Polygon([(ya,ZIN+0.3),(ya,roofZ(ya)),P(T-0.5,zt),(YP(ZIN+0.3,T-0.5),ZIN+0.3)]),XC-OUT[0]-0.3,L-WALL-0.7).transform(Minv)   # 0.2 from the lid's top on either side
for x,z in LCD_HOLES:
    if z>0: wedge=wedge-cyl_y(x,z,T-0.6,T+14,2.9)        # the two upper standoff screws are reached through the wedge
plate=(((plate+wedge).transform(M)^halfspace((0,0,-1),-(SKIN+0.3)))             # nothing lower than 0.3 above the floor skin
       -box(L-WALL-0.2,0,0,L,NOSE_Y+0.05,100)).transform(Minv)                     # and nothing over the top of the lid's end wall

def Tm(m):
    g=m.to_mesh(); return trimesh.Trimesh(np.asarray(g.vert_properties)[:,:3],np.asarray(g.tri_verts),process=True)
out=sys.argv[1]
flat=lambda dy: np.array([[1,0,0,0],[0,0,-1,0],[0,1,0,-dy]],float)   # screen frame -> on the bed: x, -z, y - dy (the plate's front face down)
for name,m,dy in(('plate',plate.transform(M),0.0),):
    t=Tm(m); print(f'{name:8s} watertight {t.is_watertight} bodies {len(t.split(only_watertight=False))} vol {t.volume/1000:.1f} cm3 '
                   f'case-frame bounds {np.round(t.bounds,2).tolist()}')
    export_held(t, f'{out}/assembled-{name}.stl')
    p=Tm(m.transform(Minv).transform(flat(dy))); p.apply_translation([-p.bounds[0][0],-p.bounds[0][1],0])
    print(f'         as printed {np.round(p.bounds[1]-p.bounds[0],2).tolist()} mm, lowest z {p.bounds[0][2]:.3f}')
    export_held(p, f'{out}/kevin-screen-{name}.stl')
# reference bodies in the case frame, for checks and pictures: the LCD as boxes
def fb(x0,y0,z0,x1,y1,z1): return Tm(box(x0,y0,z0,x1,y1,z1).transform(M))
lcd={'pcb':fb(-53,-5.6,-34.0,53,-4.0,34.0),'panel':fb(-53,-12.14,-34.36,53,-5.6,33.9),'dsi':fb(DSI[0],-4.0,-DSI[2],DSI[1],DSI[3],DSI[2])}
for i,(x,z) in enumerate(LCD_HOLES): lcd['standoff%d'%i]=Tm(cyl_y(x,z,-4.0,0.0,2.5).transform(M))
import pickle
pickle.dump(dict(lcd=lcd,M=M,XC=XC,Y0=Y0,Z0=Z0,TILT=TILT,BEZEL=BEZEL,T=T,NUT_Y=NUT_Y,BEZEL_FRONT=BEZEL_FRONT,ROOF_Y=ROOF_Y),open(f'{out}/ref.pkl','wb'))
