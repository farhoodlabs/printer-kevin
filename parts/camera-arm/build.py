"""kevin camera arm: holds a webcam in front of the bed, on the bed's centre line, from the two M8 bolts in the front face of
the Y idler. It ends in the same three-finger GoPro-style hinge as DJ_Designs' "3DO usb camera mount for Ratrig V-Minion"
(Printables 608858), so that mount's camera housing fits it, and so does parts/c920-webcam-adapter for a Logitech C920 or
C930e. Two cleats on its side take the spare length of the camera's cable.

Why not his arm: it bolts to the side of the Y idler that the front case now stands against.

Frame as parts/front-case/build.py: X from the bed extrusion's side face outward (the bed's centre line is X = -15), Y from
the cross piece toward the printer's front (the idler's front face is Y = 128), Z up from the extrusions' underside.
It prints with the face that sits on the idler on the bed, so +Y is up on the printer: every face is drawn to stand at 45
degrees or steeper from that plane.
usage: build.py outdir
"""
import sys, pickle, numpy as np, trimesh
from manifold3d import Manifold, CrossSection
from shapely.geometry import Polygon, Point, box as sbox
from shapely.geometry.polygon import orient
from shapely.ops import unary_union
SEG=64
# ---- the Y idler's front face (RatRig PP000044 y_idler): flat from Z 10 to 61.5; two M8 x 30 into the extrusion's end, heads in
# 13.5 mm counterbores 15 deep
FACE_Y=128.0
BOLT_X=-15.0; BOLT_Z=(15.0,45.0)
M8_HOLE=8.6; M8_HEAD=14.4; M8_K=8.0          # head 13 across, 8 tall
SEAT=5.0                                     # plastic under each head: M8 x 50 then reaches as far into the extrusion as the x 30 did
# ---- the part
X0,X1=-26.0,-4.0                             # 22 wide, on the bolts' line: 3.8 of wall either side of the upper bolt's way in
BASE=(5.0,62.0,13.0)                         # base block: Z range, depth (the heads sit flush in its front)
HINGE=(186.0,104.0)                          # pivot (Y, Z): 58 in front of the idler, 6 above the bed's surface (his: 63 and 7)
FR=7.0                                       # finger end radius (his fingers are 14 wide)
FING=((-7.6,-4.6),(-1.45,1.45),(4.6,7.6))    # three fingers across X, about the middle: gaps 3.15, gap centres 6.05 apart (his)
PIVOT=5.4                                    # M5
ROOT_Z=30.0                                  # where the arm's front edge leaves the base's front face
CH=2.0                                       # chamfer on the long edges
OFF=12.0                                     # the hinge stands this far toward the power supply side of the bolts' line, so that a
                                             # C920 (94 wide) ends 4 short of the screen's picture; its lens is then 12 off the bed's centre
# ---- cord wrap: two pegs on the side away from the screen, 55.6 apart, each with a ledge at its end on the side away from the
# other: one turn is about 165 mm, and 20 mm of peg takes ten turns of a 3.8 mm cable in two layers (1.6 m)
CLEAT=((148.0,42.0),(176.0,90.0))            # centres (Y, Z)
CLEAT_R=6.5; CLEAT_L=20.0; LEDGE_R=9.0; LEDGE_OUT=3.5; LEDGE_T=2.5
TIE=((159.0,84.0),(141.5,24.0))              # two zip-tie slots through the arm (Y, Z): above the wrap and below it

def cs(poly):
    out=[]
    for p in getattr(poly,'geoms',[poly]):
        p=orient(p,1.0); out.append(np.asarray(p.exterior.coords)[:-1]); out+=[np.asarray(h.coords)[:-1] for h in p.interiors]
    return CrossSection(out)
def prism_x(poly_yz,x0,x1): return Manifold.extrude(cs(poly_yz),x1-x0).transform(np.array([[0,0,1,x0],[1,0,0,0],[0,1,0,0]],float))
def cyl_y(x,z,y0,y1,r): return Manifold.cylinder(y1-y0,r,r,SEG).rotate([-90,0,0]).translate([x,y0,z])
def cyl_x(y,z,x0,x1,r): return Manifold.cylinder(x1-x0,r,r,SEG).rotate([0,90,0]).translate([x0,y,z])
def box(x0,y0,z0,x1,y1,z1): return Manifold.cube([x1-x0,y1-y0,z1-z0]).translate([x0,y0,z0])

# ---------------- side view (Y, Z)
hy,hz=HINGE; z0,z1,dep=BASE
d=np.array([hy-(FACE_Y+9.0),hz-(z1-6.0)]); d=d/np.linalg.norm(d)          # along the arm, from the base's top toward the pivot
n=np.array([d[1],-d[0]])                                                  # across it, toward the front and down
front=np.array([hy,hz])+FR*n; rear=np.array([hy,hz])-FR*n                  # where the two long edges touch the hinge's circle
t=(rear[1]-z1)/d[1]; rear0=rear-t*d                                       # the rear edge runs back to the base's top
assert d[0]>=d[1], 'the rear edge must rise at 45 degrees or more from the bed when printed'
assert rear0[0]>=FACE_Y+1.0
side=unary_union([Polygon([(FACE_Y,z0+2.0),(FACE_Y+2.0,z0),(FACE_Y+dep-2.0,z0),(FACE_Y+dep,z0+2.0),(FACE_Y+dep,ROOT_Z),tuple(front),tuple(rear),tuple(rear0),(FACE_Y,z1)]),
                  Point(hy,hz).buffer(FR,48)])
def slab(poly,x0,x1):                             # a prism across X with 45 degree chamfers on all its edges (the outline must be convex)
    poly=poly.convex_hull
    return Manifold.batch_hull([prism_x(poly.buffer(-CH,join_style=2),x0,x1),prism_x(poly,x0+CH,x1-CH)])
Yb=FACE_Y+dep; Ys=Yb-4.0; H_=np.array([hy,hz]); cut=FR+1.6               # the hinge's head starts 8.6 behind the pivot
far=lambda a,b: tuple(H_+a*d+b*n)
ahead=Polygon([far(-cut-4.0,-80),far(-cut-4.0,80),far(60,80),far(60,-80)])
base_p=side.intersection(sbox(FACE_Y-1,-50,Yb,300)); head_p=side.intersection(ahead)
slope_f=(front[1]-ROOT_Z)/(front[0]-Yb)                                   # the beam: from 4 inside the base to the head, between the two long edges
beam_p=Polygon([(Ys,ROOT_Z+(Ys-Yb)*slope_f),far(-cut,FR),far(-cut,-FR),tuple(rear0+(Ys-rear0[0])/d[0]*d)])
k=OFF/((H_-cut*d)[0]-Ys)                                                 # it leans toward -X by OFF between there and the head
lean=np.array([[1,-k,0,k*Ys],[0,1,0,0],[0,0,1,0]],float)
body=slab(base_p,X0,X1)+slab(beam_p,X0,X1).transform(lean)+slab(head_p,X0-OFF,X1-OFF)
assert 1/k>=1.0, 'the beam must lean less than 45 degrees when printed'

# ---------------- hinge: three fingers, gaps open on every side but the arm's
xm=(X0+X1)/2-OFF
gap=Point(hy,hz).buffer(cut,48).union(Polygon([far(-cut,60),far(-cut,-60),far(60,-60),far(60,60)]))
for a,b in((X0-OFF-3,xm+FING[0][0]),(xm+FING[0][1],xm+FING[1][0]),(xm+FING[1][1],xm+FING[2][0]),(xm+FING[2][1],X1-OFF+3)):
    body=body-prism_x(gap,a,b)
body=body-cyl_x(hy,hz,X0-OFF-3,X1-OFF+3,PIVOT/2)

# ---------------- base: two M8, heads flush in the front
for bz in BOLT_Z:
    body=body-cyl_y(BOLT_X,bz,FACE_Y-1,FACE_Y+dep+60,M8_HOLE/2)-cyl_y(BOLT_X,bz,FACE_Y+SEAT,FACE_Y+dep+60,M8_HEAD/2)

# ---------------- cord wrap: each cleat is a peg with a ledge at its end. Their undersides (toward the idler, down on the printer)
# come to a blunt point so that they print without support
def drop(c,r):
    y,z=c; k=r*np.sqrt(0.5)
    return unary_union([Point(y,z).buffer(r,48),Polygon([(y-k,z-k),(y-k,z+k),(y-r*np.sqrt(2)+1.5,z+1.5),(y-r*np.sqrt(2)+1.5,z-1.5)])])
ab=np.array(CLEAT[1])-np.array(CLEAT[0]); ab=ab/np.linalg.norm(ab)
CLEAT_X=[X0-k*(c[0]-Ys) for c in CLEAT]            # the beam's side face at each peg
for c,o,xf in((CLEAT[0],-ab,CLEAT_X[0]),(CLEAT[1],ab,CLEAT_X[1])):
    body=body+prism_x(drop(c,CLEAT_R),xf-CLEAT_L,xf+4.0)+prism_x(drop(tuple(np.array(c)+LEDGE_OUT*o),LEDGE_R),xf-CLEAT_L-LEDGE_T,xf-CLEAT_L+0.01)
for y,z in TIE:                                   # slots for a zip tie up to 3.6 wide, square to the arm
    q=Polygon([tuple(np.array([y,z])+a*d+b*n) for a,b in((-2.0,-1.0),(2.0,-1.0),(2.0,1.0),(-2.0,1.0))])
    body=body-prism_x(q,X0-OFF-3,X1+3)

def T(m):
    g=m.to_mesh(); return trimesh.Trimesh(np.asarray(g.vert_properties)[:,:3],np.asarray(g.tri_verts),process=True)
out=sys.argv[1]
t_=T(body); print('arm watertight',t_.is_watertight,'bodies',len(t_.split(only_watertight=False)),'vol %.1f cm3'%(t_.volume/1000),'case-frame bounds',np.round(t_.bounds,1).tolist())
t_.export(f'{out}/assembled-arm.stl')
P=np.array([[1,0,0,0],[0,0,-1,0],[0,1,0,-FACE_Y]],float)          # as printed: x, -z, y - 128 (the idler face on the bed)
p=T(body.transform(P)); p.apply_translation([-p.bounds[0][0],-p.bounds[0][1],0]); p.export(f'{out}/kevin-camera-arm.stl')
print('as printed',np.round(p.extents,1).tolist(),'lowest z %.3f'%p.bounds[0][2])
pickle.dump(dict(HINGE=HINGE,X=(X0,X1),OFF=OFF,CLEAT_X=CLEAT_X,xm=xm,d=d,n=n,CLEAT=CLEAT,CLEAT_R=CLEAT_R,CLEAT_L=CLEAT_L,LEDGE_R=LEDGE_R,LEDGE_T=LEDGE_T,LEDGE_OUT=LEDGE_OUT,BOLT_X=BOLT_X,BOLT_Z=BOLT_Z,FACE_Y=FACE_Y,SEAT=SEAT,FING=FING,FR=FR,TIE=TIE),open(f'{out}/ref.pkl','wb'))
