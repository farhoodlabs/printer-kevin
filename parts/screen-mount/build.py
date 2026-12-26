"""kevin screen mount: holds the Waveshare 4.3inch DSI LCD in front of the front case (parts/front-case), tilted back 45
degrees as on the mount it replaces. Two printed parts:

  plate    the screen's back plate. The LCD's four standoffs screw to it from behind (M2.5 x 6, heads recessed), and the
           front frame (bezel) printed earlier for this screen sits on its rim.
  bracket  bolts to the front wall of the case's BOTTOM with three M3 x 8 cap screws into the hex nuts in the wall, and
           carries the plate on two cheeks. Four M3 x 25 countersunk screws go in from the front through the bezel and
           the plate into hex nuts in the cheeks, so the screen comes off from the front.

The old mount clamped to the bed extrusion's side, in the corner the front case now fills.

Coordinates. Case frame as parts/front-case/build.py: X from the bed extrusion outward, Y from the cross piece toward
the printer's front (the case's front wall is Y = W), Z up. Screen frame as the front frame's own script: x to the
viewer's right, y into the printer (the plate is y 0..6, the LCD in front of it at y < 0), z up the plate; the DSI
connector is at -x. Screen frame -> case frame: X = XC - x, Y = Y0 - (y + z) k, Z = Z0 + (z - y) k, k = cos 45.
usage: build.py outdir
"""
import sys, numpy as np, trimesh
from manifold3d import Manifold, CrossSection
from shapely.geometry import Polygon, Point, box as sbox
from shapely.geometry.polygon import orient
from shapely.ops import unary_union
from shapely import affinity
SEG=64
# ---- the front case
W,H,SEAM,CT=104.0,60.0,29.16,12.17    # front wall plane, height, seam, lid chamfer (the plate lies parallel to it)
PAD_Z=(15.0,28.8)                     # the flat band of the BOTTOM's front wall is Z 14.67..29.16
WALL_X=(34.25,70.0,105.75); WALL_Z=22.0   # SCREEN_X, SCREEN_Z in the case script
# ---- where the screen sits
XC=70.0                               # 3.5 clear of the Y idler (X <= 5), 6.5 inside the case's outward end
Z0=30.0                               # top of the bezel at Z 65.6, under the top of the Y idler (66.5); lowest point Z -3.9
GAP=6.0                               # between the plate's back and the lid's chamfer, for the air into the lid's slots
k=np.sqrt(0.5)
Y0=W+(H-CT)+GAP*np.sqrt(2)+12*k-Z0    # 138.8
M=np.array([[-1,0,0,XC],[0,-k,-k,Y0],[0,-k,k,Z0]],float)
def P(z,y=6.0): return (Y0-(y+z)*k, Z0+(z-y)*k)          # case (Y, Z) of a screen-frame point
def Q(Y,Z): return (((Y0-Y)-(Z-Z0))/(2*k), ((Y0-Y)+(Z-Z0))/(2*k))   # screen (y, z) of a case point
# ---- the screen and its bezel (Waveshare's model and the front frame's script)
OUT=(61.5,-34.6,36.0,3.0)             # bezel outline: half width, bottom, top, corner chamfer
LCD_HOLES=[(sx*49.65,sz*30.90) for sx in(-1,1) for sz in(-1,1)]   # M2.5 standoffs, 4 tall
BEZEL=[(sx*56.5,sz*24.0) for sx in(-1,1) for sz in(-1,1)]         # the bezel's four M3 countersunk screws
BEZEL_FRONT=-14.34                    # the bezel's face: an M3 x 25 flat head ends at y 10.7
DSI=(-52.0,-47.2,11.2,1.68)           # connector: x range, half length along z, how far it stands behind the plate's face
T=6.0                                 # plate thickness
NUT_Y=(7.8,10.5)                      # hex nut slot in the cheeks: 1.8 of plastic in front of the nut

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
plate=prism_y(rim.difference(window).difference(notch),0,T)
for x,z in LCD_HOLES:
    head=Point(x,z).buffer(2.75,32)
    if z<0: head=unary_union([head,sbox(x-2.75,z-6,x+2.75,z)])        # 0.4 from the bottom edge: the pocket opens through it
    plate=plate-cyl_y(x,z,-1,T+1,1.45)-prism_y(head,3.0,T+1)
for x,z in BEZEL: plate=plate-cyl_y(x,z,-1,T+1,1.7)

# ---------------- bracket
# Drawn round the load: a press on the glass acts square to it, down and back at 45 degrees, and through the middle of
# the screen that line passes 20 mm under the flat band of the case's front wall. So the bracket does not hang from that
# band alone. Its seat follows the case's front from the band down the sloped foot and under the floor (a saddle), and
# every rib fills the whole wedge between that seat and the back of the plate. Pressing down turns the bracket into the
# case's floor and wall in plain bearing; lifting it is held by three screws through the floor, 24 mm behind and 22 mm
# below the three in the wall. Nothing bears on the lid.
CB=14.67                              # the case's underside chamfer: the sloped foot of its front wall
LEG,LIP,FOOT_Y0=4.0,6.0,72.0          # saddle: thickness along the foot, thickness under the floor, how far back under it
FLOOR_X=(35.0,70.0,105.0); FLOOR_Y=80.0   # SCREEN_FLOOR in the case script
def prism_z(poly,z0,z1): return Manifold.extrude(cs(poly),z1-z0).translate([0,0,z0])
co=W-CB+LEG*np.sqrt(2)                # outer face of the leg: Y - Z = co
zp=W+6.0-co                           # where that face meets the front of the pad
seat=[(W-CB,0.0),(W,CB),(W,PAD_Z[1])]                                     # against the case: floor, foot, flat band
under=[(co-LIP,-LIP),(FOOT_Y0,-LIP),(FOOT_Y0,0.0)]                         # the lip under the floor
saddle=Polygon(seat+[(W+6.0,PAD_Z[1]),(W+6.0,zp)]+under)
LIP_X0=30.0                           # no lip under the floor nearer the bed extrusion than this: the power wires come up through
                                      # the floor there (X 12..26), so that end sits on the band and the foot only
saddle0=Polygon(seat+[(W+6.0,PAD_Z[1]),(W+6.0,zp),(co,0.0)])
side0=Polygon(seat+[(W+0.6,PAD_Z[1]),P(30,11),P(30),P(-30),P(-30,18),(co,0.0)])
side0_f=Polygon([Q(*p) for p in side0.exterior.coords[:-1]])
side=Polygon(seat+[(W+0.6,PAD_Z[1]),P(30,11),P(30),P(-30),P(-30,18)]+under)   # a rib: the saddle and the wedge up to the plate
side_f=Polygon([Q(*p) for p in side.exterior.coords[:-1]])              # the same outline in the screen's (y, z)
ends=side0_f.intersection(unary_union([sbox(0,18.5,26,40),sbox(0,-40,26,-18.5)]))   # round the nuts the cheeks are 2.5 thicker
                                                                       # inward; between them they stay clear of the DSI ribbon
br=Manifold()
for sx in(-1,1):
    x0,x1=sorted((sx*52.5,sx*60.5)); br=br+prism_x(side0_f if sx>0 else side_f,x0,x1)   # the two cheeks, which also hold the plate's screws
    x0,x1=sorted((sx*50.0,sx*52.6)); br=br+prism_x(ends,x0,x1)
    x0,x1=sorted((sx*15.5,sx*19.5)); br=br+prism_x(side_f,x0,x1)        # two ribs between them
for z0,z1 in((24.0,30.0),(-30.0,-24.0)): br=br+prism_y(sbox(-52.6,z0,52.6,z1),T,T+5.0)   # a rail under the plate, top and bottom
for x,z in BEZEL:
    sx=np.sign(x); r=5.8/np.sqrt(3)
    trap=unary_union([affinity.translate(hexagon(r,0),x,z),sbox(min(x,sx*62),z-2.9,max(x,sx*62),z+2.9)])   # nut slides in from the side
    br=br-cyl_y(x,z,T-1,17.0,1.7)-prism_y(trap,*NUT_Y)
br=br.transform(M)+prism_x(saddle,LIP_X0,XC+60.5)+prism_x(saddle0,XC-60.5,LIP_X0+0.01)
for x in WALL_X: br=br-cyl_y(x,WALL_Z,W-1,W+7,1.7)-cyl_y(x,WALL_Z,W+6.0-3.2,W+80,3.1)   # M3 x 8 cap screw, head sunk 3.2
r=5.8/np.sqrt(3)
for x in FLOOR_X:                                                       # M3 x 8 from inside the case; the nut slides into the lip from behind
    trap=unary_union([affinity.rotate(hexagon(r,0),-90,origin=(0,0)),sbox(-2.9,FOOT_Y0-1-FLOOR_Y,2.9,0)])
    br=br-Manifold.cylinder(LIP+2,1.7,1.7,SEG).translate([x,FLOOR_Y,-LIP-1])-prism_z(affinity.translate(trap,x,FLOOR_Y),-1.5-2.7,-1.5)
br=br-(halfspace((0,1,0),W)^halfspace((0,0,-1),0.0)^halfspace((0,1,-1),W-CB))   # nothing inside the case's outline
br=br-box(-50,W-1,PAD_Z[1],250,W+0.6,H+50)                 # nothing against the lid: it lifts straight up
br=br^halfspace((0,1,1),Y0+Z0-2*T*k)                       # nothing in front of the plate's back

def Tm(m):
    g=m.to_mesh(); return trimesh.Trimesh(np.asarray(g.vert_properties)[:,:3],np.asarray(g.tri_verts),process=True)
out=sys.argv[1]
Minv=np.linalg.inv(np.vstack([M,[0,0,0,1]]))[:3]
flat=lambda dy: np.array([[1,0,0,0],[0,0,-1,0],[0,1,0,-dy]],float)   # screen frame -> on the bed: x, -z, y - dy
for name,m,dy in(('plate',plate.transform(M),0.0),('bracket',br,T)):
    t=Tm(m); print(f'{name:8s} watertight {t.is_watertight} bodies {len(t.split(only_watertight=False))} vol {t.volume/1000:.1f} cm3 '
                   f'case-frame bounds {np.round(t.bounds,2).tolist()}')
    t.export(f'{out}/assembled-{name}.stl')
    p=Tm(m.transform(Minv).transform(flat(dy))); p.apply_translation([-p.bounds[0][0],-p.bounds[0][1],0])
    print(f'         as printed {np.round(p.bounds[1]-p.bounds[0],2).tolist()} mm, lowest z {p.bounds[0][2]:.3f}')
    p.export(f'{out}/kevin-screen-{name}.stl')
# reference bodies in the case frame, for checks and pictures: the LCD as boxes
def fb(x0,y0,z0,x1,y1,z1): return Tm(box(x0,y0,z0,x1,y1,z1).transform(M))
lcd={'pcb':fb(-53,-5.6,-34.0,53,-4.0,34.0),'panel':fb(-53,-12.14,-34.36,53,-5.6,33.9),'dsi':fb(DSI[0],-4.0,-DSI[2],DSI[1],DSI[3],DSI[2])}
for i,(x,z) in enumerate(LCD_HOLES): lcd['standoff%d'%i]=Tm(cyl_y(x,z,-4.0,0.0,2.5).transform(M))
import pickle
pickle.dump(dict(lcd=lcd,M=M,XC=XC,Y0=Y0,Z0=Z0,BEZEL=BEZEL,WALL_X=WALL_X,WALL_Z=WALL_Z,FLOOR_X=FLOOR_X,FLOOR_Y=FLOOR_Y,LIP=LIP,LIP_X0=LIP_X0,T=T,NUT_Y=NUT_Y,BEZEL_FRONT=BEZEL_FRONT),open(f'{out}/ref.pkl','wb'))
