"""kevin power supply mount: two end brackets and a front cap for a Mean Well UHP-350 (220 x 62 x 31) beside the bed extrusion.

They take the place of the two supports and the front cover of Aldoale's "UHP-350 Power supply for RatRing V-Minion Slim
Support" (Printables 298752, CC BY-ND, not included here). The owner, 2026-12-26: the supply hangs too low and too near the
Y axis: 15 mm further out, 15 mm up, clear of the Y carriage, and a front cap that matches the Y idler beside it.

The brackets are drawn from scratch. What is kept from his supports so that the owner's hardware and his other covers carry
over: two M6 into the extrusion's side slots through a 6 mm plate, four M3 into the supply through a 5 mm plate 62 tall, the M3
holes 46.4 apart and 3.2 from the supply's ends, and his two 2.8 mm holes in each plate's end.

The front cap is Rat Rig's own Y idler (PP000044 y_idler, CC BY-NC-SA 4.0), mirrored so that the two stand as a pair, with
its logo and the screw holes it no longer needs filled and its slot for the extrusion widened for the supply's end (the owner,
2026-12-26: "copy the exact same shape minus the logo and any unnecessary screw holes"). It stands beside the idler, the same
height, front faces level.

Frame as parts/front-case/build.py: X from the bed extrusion's side face on the front-case side (the supply's side face is
X = -30), Y toward the printer's front, Z up from the extrusions' underside.
usage: build.py outdir ratrig-y_idler.stl
"""
import sys, pickle, numpy as np, trimesh
from manifold3d import Manifold, CrossSection
from shapely.geometry import Polygon, Point, box as sbox
from shapely.geometry.polygon import orient
from shapely.ops import unary_union
SEG=64
# ---- frame
XF=-30.0                             # the bed extrusion's side face
SLOT_Z=(15.0,45.0)                   # its two slots
BELT_Z=51.4                          # underside of the Y belt's lower run, which is 6.7 to 15.7 out from the extrusion
# ---- his supports, measured from his files: plate against the extrusion 6 thick and 49 tall with its top 0.4 under the belt's
# level (it stands inside the belt), 32 from the extrusion to the supply, the supply 20.8 above the extrusions' underside at its middle
OLD_OUT=32.0; OLD_MID=20.8
OUT,UP=15.0,15.0                     # the owner's move
# ---- the supply
PW,PT,PL=62.0,31.0,220.0             # tall, thick, long as it hangs
XP=XF-OLD_OUT-OUT                    # its face against the brackets: -77
ZM=OLD_MID+UP                        # its middle: 35.8
M3_Z=(ZM-23.2,ZM+23.2); M3_END=3.2   # its four M3
YFRONT=91.0                          # its front end, where his supports put it on a V-Minion by my reading of them (the brackets fill
                                     # the 210 mm of slot between the Y motor's cage and the Y idler; the supply overhangs 11 at the front)
# ---- brackets
T_IN,T_OUT=6.0,5.0                   # plate on the extrusion, plate on the supply
IN_Z=(3.05,52.05)                    # his plate on the extrusion, unchanged
RIB_LO=(ZM-PW/2,ZM-PW/2+4.0)         # lower rib, under the lower M6 head and the supply's lower screws
RIB_MID=(28.0,33.0)                  # middle rib, between the two M6 heads
LEN=25.0; LEN_FRONT=36.0             # along the extrusion: both brackets, and the front one's plate on the supply
M6_U=12.5                            # the M6 pair, from each bracket's rear end
CAP_SCREW_Z=(12.0,22.0); CAP_SCREW_X=-67.5   # the cap's two screws, from behind through a tab on the front bracket
TAB=4.0                              # that tab's thickness
END_Z=(ZM-15.0,ZM+15.0)              # his two 2.8 mm holes in each plate's end
# ---- front cap: Rat Rig's Y idler. In their file X is across, Y down and Z back from the front face; in this frame the idler
# is X -52.2..5, Y 80..128, Z 0..66.5
IDLER_Y=(80.0,128.0)
GAP=0.35

def cs(poly):
    out=[]
    for p in getattr(poly,'geoms',[poly]):
        p=orient(p,1.0); out.append(np.asarray(p.exterior.coords)[:-1]); out+=[np.asarray(h.coords)[:-1] for h in p.interiors]
    return CrossSection(out)
def prism_y(poly_xz,y0,y1):          # a polygon in (X, Z) pushed along Y
    return Manifold.extrude(cs(Polygon([(x,-z) for x,z in poly_xz.exterior.coords])),y1-y0).transform(np.array([[1,0,0,0],[0,0,1,y0],[0,-1,0,0]],float))
def cyl_x(y,z,x0,x1,r): return Manifold.cylinder(x1-x0,r,r,SEG).rotate([0,90,0]).translate([x0,y,z])
def cyl_y(x,z,y0,y1,r): return Manifold.cylinder(y1-y0,r,r,SEG).rotate([-90,0,0]).translate([x,y0,z])
def box(x0,y0,z0,x1,y1,z1): return Manifold.cube([x1-x0,y1-y0,z1-z0]).translate([x0,y0,z0])
def T(m):
    g=m.to_mesh(); return trimesh.Trimesh(np.asarray(g.vert_properties)[:,:3],np.asarray(g.tri_verts),process=True)

ZP=(ZM-PW/2,ZM+PW/2)                 # the plate on the supply, and the supply: 4.8 to 66.8
XG0,XG1=XP+T_OUT,XF-T_IN             # between the plates: -72 to -36
def bracket(y0,front):
    """One bracket with its rear end at y0. Section in (X, Z): plate on the extrusion, two ribs, plate on the supply, and a
    buttress from the middle rib up the back of that plate. It stays under the belt out to 20 from the extrusion."""
    L1=LEN_FRONT if front else LEN
    sec=unary_union([sbox(XG1,IN_Z[0],XF,IN_Z[1]),sbox(XG0-0.01,RIB_LO[0],XG1+0.01,RIB_LO[1]),sbox(XG0-0.01,RIB_MID[0],XG1+0.01,RIB_MID[1]),
                     Polygon([(XG0-0.01,RIB_MID[1]-0.01),(XG0+17.0,RIB_MID[1]-0.01),(XG0-0.01,ZP[1]-4.0)])])
    b=prism_y(sec,y0,y0+LEN)+box(XP,y0,ZP[0],XG0,y0+L1,ZP[1])
    for z in SLOT_Z:                 # M6 into the slot, head on the 6 mm plate; a 7 mm way in for a hex key from the supply's side
        b=b-cyl_x(y0+M6_U,z,XF-T_IN-1,XF+1,3.2)-cyl_x(y0+M6_U,z,XP-1,XG1-0.01,3.5)-cyl_x(y0+M6_U,z,XG0+0.01,XG1-0.01,5.6)
    ym=y0+L1-M3_END if front else y0+M3_END
    for z in M3_Z:                   # M3 into the supply, head on the back of the 5 mm plate
        b=b-cyl_x(ym,z,XP-1,XG0+1,1.7)-cyl_x(ym,z,XG0-0.01,XG0+25,3.3)
    ye=y0+L1 if front else y0        # his two 2.8 mm holes in the plate's end, 10 deep
    for z in END_Z:
        b=b-(cyl_y(XP+T_OUT/2,z,ye-10.0,ye+1,1.4) if front else cyl_y(XP+T_OUT/2,z,ye-1,ye+10.0,1.4))
    return b
# ---------------- brackets
YR=YFRONT-PL                         # the supply's rear end
rear=bracket(YR,False); front=bracket(YFRONT-LEN_FRONT,True)
# the front one ends in a tab between its two ribs: two M3 go through it from behind into the cap
yt=YFRONT-LEN_FRONT+LEN               # the bracket's front end, and the cap's rear face: 80
assert abs(yt-IDLER_Y[0])<1e-6
front=front+box(XG0-0.01,yt-TAB,RIB_LO[1]-0.01,XG0+16.0,yt,RIB_MID[0]+0.01)
for z in CAP_SCREW_Z: front=front-cyl_y(CAP_SCREW_X,z,yt-TAB-1,yt+1,1.7)

# ---------------- front cap: their idler, holes filled, mirrored, slot widened
it=trimesh.load(sys.argv[2]); v=it.vertices
it=trimesh.Trimesh(np.c_[-v[:,0]-23.6,128.0-v[:,2],35.75-v[:,1]],it.faces,process=True)       # into this frame (two axes turned over)
idler=Manifold(__import__('manifold3d').Mesh(vert_properties=np.asarray(it.vertices,np.float32),tri_verts=np.asarray(it.faces,np.uint32)))
hull=idler.hull()
plugs=Manifold()
for z in SLOT_Z:
    plugs=plugs+cyl_y(-15.0,z,100.0,129.0,7.3)                 # the two M8 through the front
    plugs=plugs+cyl_x(90.0,z,-0.0,5.5,3.7)+cyl_x(90.0,z,-53.0,-30.0,5.6)   # the four M6 through the cheeks
plugs=plugs+box(-41.0,126.4,19.5,-23.0,128.5,52.5)             # the logo
plugs=plugs+cyl_x(116.0,58.5,-34.2,-6.9,3.2)+box(-7.0,113.39,54.49,5.5,118.61,67.0)   # the pulley bolt's hole and its nut's slot (its head
                                                               # end stays: see below)
cap=idler+(plugs^hull)
cap=cap.mirror([1,0,0]).translate([XP-PT/2-15.0,0,0])         # mirrored, its slot centred on the supply: the thick cheek toward the idler
x_thick=cap.bounding_box()[3]                                  # the cap's side toward the idler
cap=cap-box(XP-PT-GAP,IDLER_Y[0]-1,-5,XP+GAP,IDLER_Y[0]+20.35,100)            # the slot, widened from 30 to the supply's 31 and a gap
cap=cap-box(XP-0.01,IDLER_Y[0]-1,ZP[0]-0.4,XG0+GAP,YFRONT+0.5,ZP[1]+0.4)    # room for the end of the bracket's plate
for z in M3_Z: cap=cap-cyl_x(YFRONT-M3_END,z,XG0-0.01,XG0+3.6,3.5)          # and for the heads of the supply's two front screws
for z in CAP_SCREW_Z: cap=cap-cyl_y(CAP_SCREW_X,z,IDLER_Y[0]-1,IDLER_Y[0]+12.0,1.4)   # 2.8 mm holes for the two M3 x 12 from behind
cap=cap-cyl_x(116.0,58.5,x_thick-4.2,x_thick+1,5.3)            # the idler's pulley bolt head stands 5 proud opposite this wall

out=sys.argv[1]
psu=box(XP-PT,YR,ZP[0],XP,YFRONT,ZP[1])
for name,m in(('bracket-front',front),('bracket-rear',rear),('front-cap',cap)):
    t=T(m); print(f'{name:14s} watertight {t.is_watertight} bodies {len(t.split(only_watertight=False))} vol {t.volume/1000:.1f} cm3 bounds {np.round(t.bounds,2).tolist()}')
    t.export(f'{out}/assembled-{name}.stl')
    v=t.vertices
    if name=='front-cap': q=trimesh.Trimesh(np.c_[-v[:,0],v[:,2],IDLER_Y[1]-v[:,1]],t.faces,process=True)   # front face on the bed, as their idler prints
    else: q=trimesh.Trimesh(np.c_[v[:,0],-v[:,2],v[:,1]],t.faces,process=True)                            # rear end on the bed
    q.fix_normals(); q.apply_translation(-q.bounds[0]); q.export(f'{out}/kevin-psu-{name}.stl')
    print(f'               as printed {np.round(q.extents,1).tolist()}')
T(idler).export(f'{out}/ref-idler.stl')
T(psu).export(f'{out}/ref-psu.stl')
pickle.dump(dict(XP=XP,ZP=ZP,YR=YR,YFRONT=YFRONT,PT=PT,M3_Z=M3_Z,M3_END=M3_END,SLOT_Z=SLOT_Z,M6_U=M6_U,LEN=LEN,LEN_FRONT=LEN_FRONT,XG0=XG0,XG1=XG1,XF=XF,CAP_SCREW_Z=CAP_SCREW_Z,CAP_SCREW_X=CAP_SCREW_X,yt=yt,x_thick=x_thick,BELT_Z=BELT_Z,OLD_OUT=OLD_OUT,OLD_MID=OLD_MID),open(f'{out}/ref.pkl','wb'))
