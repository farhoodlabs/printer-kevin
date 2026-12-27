"""kevin power supply mount: two end brackets for a Mean Well UHP-350 (220 x 62 x 31) beside the bed extrusion.

They take the place of the two supports of Aldoale's "UHP-350 Power supply for RatRing V-Minion Slim Support" (Printables
298752, CC BY-ND, not included here) and hold the supply 15 mm further out and 15 mm higher. His front cover, back cover,
IEC support and side door go on these brackets unchanged, as they go on his supports.

The owner, 2026-12-26: the supply hangs too low and too near the Y axis: 15 mm further out, 15 mm up, clear of the Y
carriage; 15 mm between whatever stands in front of the supply and the Y idler, for the accelerometer and its wire.
That day a front cap in the Y idler's shape was drawn at his word, with a camera arm on it. Both are gone: the arm at
"remove the old camera mount off the front of the uhp350", the cap at "you didn't use any of the front (dc) part of
aldoales mount why? it would be better to combine from what im' seeing". His front cover had never been tried on the new
bracket. It fits: it is a sleeve over the supply's last 36 mm, the terminals and the end of the bracket's plate, with
19 mm in front of the supply's end for the leads and a way out for them. With the cap gone the supply is also back where
his supports hold it along the extrusion: these brackets are his supports' places and plate lengths, moved out and up. The cap was a block that stood in front of the
supply and left the terminals open.

The brackets are drawn from scratch. What is kept from his supports so that the owner's hardware and his covers carry
over: two M6 into the extrusion's side slots through a 6 mm plate, four M3 for the supply through a 5 mm plate 62 tall,
46.4 apart, the plate ending level with each end of the supply, and his two 2.8 mm holes in each of those ends.

The supply's four mountings are open 3.3 mm slots in its base, 214 x 46.4 apart, 3 from each end (Mean Well's drawing; his
holes and the first drawing here had them 3.2 from the ends). They are not threaded: a screw goes in from the supply's
cover side, as Mean Well mean it to, and needs a nut. The nuts are held in slots in the plates (issue #24).

Frame as parts/front-case/build.py: X from the bed extrusion's side face on the front-case side (the supply's side face is
X = -30), Y toward the printer's front, Z up from the extrusions' underside.
usage: build.py outdir ratrig-y_idler.stl      (their idler is only written out again, as what the checks test against)
"""
import sys, pickle, numpy as np, trimesh
from manifold3d import Manifold, CrossSection, Mesh
from shapely.geometry import Polygon, box as sbox
from shapely.geometry.polygon import orient
from shapely.ops import unary_union
SEG=64
# ---- frame
XF=-30.0                             # the bed extrusion's side face
SLOT_Z=(15.0,45.0)                   # its two slots
BELT_Z=51.4                          # underside of the Y belt's lower run, which is 6.7 to 15.7 out from the extrusion
IDLER_X=(-52.2,5.0); IDLER_Y=(80.0,128.0)   # the Y idler; it is 66.5 tall
# ---- his supports, measured from his files: plate against the extrusion 6 thick and 49 tall with its top 0.4 under the belt's
# level (it stands inside the belt), 32 from the extrusion to the supply, the supply 20.8 above the extrusions' underside at its middle
OLD_OUT=32.0; OLD_MID=20.8
OUT,UP=15.0,15.0                     # the owner's move
# ---- the supply
PW,PT,PL=62.0,31.0,220.0             # tall, thick, long as it hangs
XP=XF-OLD_OUT-OUT                    # its face against the brackets: -77
ZM=OLD_MID+UP                        # its middle: 35.8
M3_Z=(ZM-23.2,ZM+23.2); M3_END=3.0   # its four mounting slots: 46.4 apart, 3 from each end (Mean Well's drawing)
NUT_AF,NUT_T=5.7,2.6                 # slot for an M3 hex nut, 5.5 across flats and 2.4 thick, in each plate at each of those
NUT_SKIN,NUT_PAD=2.0,2.0             # plastic between the nut and the supply; a pad on the plate's back, so that 2.4 is left behind the nut
# ---- brackets
T_IN,T_OUT=6.0,5.0                   # plate on the extrusion, plate on the supply
IN_Z=(3.05,52.05)                    # his plate on the extrusion, unchanged
RIB_LO=(ZM-PW/2,ZM-PW/2+4.0)         # lower rib, under the lower M6 head and the supply's lower screws
RIB_MID=(28.0,33.0)                  # middle rib, between the two M6 heads
LEN=25.0                             # along the extrusion
M6_U=12.5                            # the M6 pair, from each bracket's rear end
Y_FB=IDLER_Y[0]-LEN                  # front bracket: 55 to 80, as his front support's body; its front end against the idler's rear face
HIS_FRONT=36.0                       # his front support is this long: its plate on the supply runs 11 mm on, to the supply's front end
YFRONT=Y_FB+HIS_FRONT                # the supply's front end, where his supports hold it now: 91, 11 mm in front of the idler's rear face.
                                     # (While a solid cap stood in front of it, P3, the supply was drawn 11.3 mm further back. That reason is gone.)
Y_RB=Y_FB-184.0                      # rear bracket: -129 to -104 (the M6 pairs are 184 apart, as on his)
END_Z=(ZM-15.0,ZM+15.0)              # his two 2.8 mm holes in the end of each plate, for the long screws of his covers
END_DEPTH=10.0                       # their depth (his: 6.5)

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
YS0=YFRONT-PL                        # the supply's rear end
def bracket(y0,front):
    """One bracket with its rear end at y0. Section in (X, Z): plate on the extrusion, two ribs, plate on the supply. Between
    the plates nothing stands above the middle rib, so the 15 mm the owner wants between the cap and the idler for the
    accelerometer and its wire runs on behind the cap, over both brackets, down to 33 above the extrusions' underside.
    (Until 2026-12-26 a diagonal brace stood in it. The supply's pull on the upper screws is about 1 N.)"""
    sec=unary_union([sbox(XG1,IN_Z[0],XF,IN_Z[1]),sbox(XG0-0.01,RIB_LO[0],XG1+0.01,RIB_LO[1]),sbox(XG0-0.01,RIB_MID[0],XG1+0.01,RIB_MID[1])])
    ye=YFRONT if front else YS0                       # the plate's outer end is the supply's end: his covers meet it there
    ya,yb=(y0,ye) if front else (ye,y0+LEN)           # so the front plate runs 11 mm beyond the bracket's body, as on his front support
    b=prism_y(sec,y0,y0+LEN)+box(XP,ya,ZP[0],XG0,yb,ZP[1])
    for z in SLOT_Z:                 # M6 into the slot, head on the 6 mm plate; a 7 mm way in for a hex key from the supply's side
        b=b-cyl_x(y0+M6_U,z,XF-T_IN-1,XF+1,3.2)-cyl_x(y0+M6_U,z,XP-1,XG1-0.01,3.5)-cyl_x(y0+M6_U,z,XG0+0.01,XG1-0.01,5.6)
    ym=YFRONT-M3_END if front else YS0+M3_END
    yend,sg=(ye,1.0) if front else (ye,-1.0)               # the plate's outer end, and which way that is
    for z in M3_Z:                   # M3 x 8 from the supply's cover side, through its slot, into a nut that slides into the plate from its end.
        # His covers stand against the plates' ends, in front of the mouths. Flats above and below, a corner leading; the mouth is flared.
        ya,yb=sorted((ym-sg*2.5,yend)); ra,rb=sorted((ym-sg*4.5,ym-sg*4.49))      # the pad runs out in a 45 degree ramp at its inner end,
        b=b+Manifold.batch_hull([box(XG0-0.01,ya,z-4.6,XG0+NUT_PAD,yb,z+4.6),box(XG0-0.01,ra,z-4.6,XG0+0.01,rb,z+4.6)])   # which faces the bed as it prints
        x0,x1=XP+NUT_SKIN,XP+NUT_SKIN+NUT_T
        slot=Manifold.cylinder(NUT_T,NUT_AF/np.sqrt(3),NUT_AF/np.sqrt(3),6).rotate([0,0,90]).rotate([0,90,0]).translate([x0,ym,z])
        ca,cb=sorted((ym,yend+sg*0.5)); slot=slot+box(x0,ca,z-NUT_AF/2,x1,cb,z+NUT_AF/2)
        ma,mb=sorted((yend-sg*1.5,yend-sg*1.49)); na,nb=sorted((yend-sg*0.01,yend+sg*0.5))
        slot=slot+Manifold.batch_hull([box(x0,ma,z-NUT_AF/2,x1,mb,z+NUT_AF/2),box(x0,na,z-NUT_AF/2-0.5,x1,nb,z+NUT_AF/2+0.5)])
        b=b-cyl_x(ym,z,XP-1,XG0+NUT_PAD+1,1.7)-slot
    for z in END_Z:                  # his two 2.8 mm holes in the plate's outer end
        b=b-(cyl_y(XP+T_OUT/2,z,ye-END_DEPTH,ye+1,1.4) if front else cyl_y(XP+T_OUT/2,z,ye-1,ye+END_DEPTH,1.4))
    return b
front=bracket(Y_FB,True); rear=bracket(Y_RB,False)

# ---------------- their idler, in this frame: what the checks test against
it=trimesh.load(sys.argv[2]); v=it.vertices
it=trimesh.Trimesh(np.c_[-v[:,0]-23.6,128.0-v[:,2],35.75-v[:,1]],it.faces,process=True)       # two axes turned over
idler=Manifold(Mesh(vert_properties=np.asarray(it.vertices,np.float32),tri_verts=np.asarray(it.faces,np.uint32)))

out=sys.argv[1]
psu=box(XP-PT,YS0,ZP[0],XP,YFRONT,ZP[1])
# as printed. Every turn below is a turn, not a mirror: checked with the determinant
TURN={'bracket-front':np.array([[1,0,0],[0,0,-1],[0,1,0]],float),    # rear end on the bed
      'bracket-rear': np.array([[1,0,0],[0,0,1],[0,-1,0]],float)}    # front end on the bed, the plate's long end up
for name,m in(('bracket-front',front),('bracket-rear',rear)):
    t=T(m); print(f'{name:17s} watertight {t.is_watertight} bodies {len(t.split(only_watertight=False))} vol {t.volume/1000:.1f} cm3 bounds {np.round(t.bounds,2).tolist()}')
    t.export(f'{out}/assembled-{name}.stl')
    R=TURN[name]; assert abs(np.linalg.det(R)-1)<1e-9
    q=trimesh.Trimesh(t.vertices@R.T,t.faces,process=True); q.apply_translation(-q.bounds[0]); assert abs(q.volume-t.volume)<1e-3*abs(t.volume)
    q.export(f'{out}/kevin-psu-{name}.stl'); print(f'                  as printed {np.round(q.extents,1).tolist()}')
T(idler).export(f'{out}/ref-idler.stl'); T(psu).export(f'{out}/ref-psu.stl')
pickle.dump(dict(XP=XP,ZP=ZP,YS0=YS0,YFRONT=YFRONT,PT=PT,M3_Z=M3_Z,M3_END=M3_END,SLOT_Z=SLOT_Z,M6_U=M6_U,LEN=LEN,Y_FB=Y_FB,Y_RB=Y_RB,XG0=XG0,XG1=XG1,XF=XF,
                 END_Z=END_Z,END_DEPTH=END_DEPTH,T_OUT=T_OUT,HIS_FRONT=HIS_FRONT,BELT_Z=BELT_Z,OLD_OUT=OLD_OUT,OLD_MID=OLD_MID,FACE=IDLER_Y[1],NUT_SKIN=NUT_SKIN,NUT_T=NUT_T,NUT_PAD=NUT_PAD),open(f'{out}/ref.pkl','wb'))
