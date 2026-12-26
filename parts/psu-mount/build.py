"""kevin power supply mount: two end brackets and a front cap for a Mean Well UHP-350 (220 x 62 x 31) beside the bed extrusion.

They take the place of the two supports and the front cover of Aldoale's "UHP-350 Power supply for RatRing V-Minion Slim
Support" (Printables 298752, CC BY-ND, not included here). The owner, 2026-12-26: the supply hangs too low and too near the
Y axis: 15 mm further out, 15 mm up, clear of the Y carriage, and a front cap that matches the Y idler beside it.

Drawn from scratch. What is kept from his supports so that the owner's hardware and his other covers carry over: two M6 into
the extrusion's side slots through a 6 mm plate, four M3 into the supply through a 5 mm plate 62 tall, the M3 holes 46.4
apart and 3.2 from the supply's ends, and his two 2.8 mm holes in each plate's end.

Frame as parts/front-case/build.py: X from the bed extrusion's side face on the front-case side (the supply's side face is
X = -30), Y toward the printer's front, Z up from the extrusions' underside.
usage: build.py outdir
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
CAP_Z=(ZM-15.0,ZM+15.0)              # the front cap's two screws (where his plate has its two holes)
# ---- front cap, in the Y idler's manner: flat front between 10 and 61.5 above the underside, chamfered above and below, two
# counterbored screws one above the other 30 apart
WALL=2.4; GAP=0.35
NOSE=11.0                            # the cap's front face stands this far in front of the supply's end
COVER=30.0                           # and it covers this much of the supply
FLAT_Z=(10.0,61.5)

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
    for z in CAP_Z:
        b=b-(cyl_y(XP+T_OUT/2,z,ye-10.0,ye+1,1.4) if front else cyl_y(XP+T_OUT/2,z,ye-1,ye+10.0,1.4))
    return b
# ---------------- brackets
YR=YFRONT-PL                         # the supply's rear end
rear=bracket(YR,False); front=bracket(YFRONT-LEN_FRONT,True)
# the front one carries two blocks for the cap's screws on the back of its plate, each on a 45 degree corbel so that it prints
BW=6.5                               # 1.85 of plastic round each 2.8 mm hole; the blocks end 6.5 from the plate, 4 short of where the
                                     # carriage's belt clamp reaches
for z in CAP_Z:
    blk=Manifold.batch_hull([box(XG0-0.01,YFRONT-10.0,z-BW/2,XG0+BW,YFRONT,z+BW/2),box(XG0-0.01,YFRONT-10.0-BW,z-BW/2,XG0+0.2,YFRONT-10.0,z+BW/2)])
    front=front+blk-cyl_y(XG0+BW/2,z,YFRONT-10.0,YFRONT+1,1.4)
for z in M3_Z: front=front-cyl_x(YFRONT-M3_END,z,XG0-0.01,XG0+25,3.3)       # keep the supply's screw heads clear of them

# ---------------- front cap
yf=YFRONT+NOSE                       # its front face
x_out=XP-PT-GAP-WALL                 # outer side: -110.75
x_in=XG0+BW+0.5                      # inner side of its nose, past the blocks: -64
z_lo,z_hi=ZP[0]-GAP-WALL,ZP[1]+GAP+WALL
def cap_solid(grow):
    """The cap's outline grown by `grow` (negative: its hollow). Side view (Y back from the front face, Z): flat front, chamfer above
    and below as on the idler. Plan: 5 mm chamfers on the two upright front edges."""
    g=grow
    side=Polygon([(-g,FLAT_Z[0]-g*0.4),(-g,FLAT_Z[1]+g*0.4),(z_hi+g-FLAT_Z[1]-g*0.4-g,z_hi+g),(NOSE+COVER,z_hi+g),(NOSE+COVER,z_lo-g),((FLAT_Z[0]-z_lo)*1.27-g*0.3,z_lo-g)])
    s=Manifold.extrude(cs(side),(x_in+g)-(x_out-g)).transform(np.array([[0,0,1,x_out-g],[-1,0,0,yf],[0,1,0,0]],float))   # (d, z, w) -> X = x_out - g + w, Y = yf - d, Z = z
    ch=5.0+g*0.41
    plan=Polygon([(x_out-g+ch,yf+g),(x_in+g-ch,yf+g),(x_in+g,yf+g-ch),(x_in+g,yf-NOSE-COVER-1),(x_out-g,yf-NOSE-COVER-1),(x_out-g,yf+g-ch)])
    return s^Manifold.extrude(cs(plan),200).translate([0,0,-50])
cap=cap_solid(0.0)-(cap_solid(-WALL)^box(-500,-500,-500,500,yf-WALL,500))
cap=cap-box(XG0-GAP,YFRONT-COVER-2,z_lo-1,x_in+5,YFRONT+0.01,z_hi+1)        # behind its nose it is open toward the extrusion, round the bracket
for z in CAP_Z:                      # two posts from the front wall to the bracket's blocks; M3 x 20, heads in 6.5 mm counterbores 3.2 deep
    cap=cap+box(XG0+0.2,YFRONT+0.3,z-BW/2,XG0+BW,yf-WALL+0.01,z+BW/2)
    cap=cap-cyl_y(XG0+BW/2,z,YFRONT-1,yf+1,1.7)-cyl_y(XG0+BW/2,z,yf-3.2,yf+1,3.25)
cap=cap^cap_solid(0.0)

out=sys.argv[1]
psu=box(XP-PT,YR,ZP[0],XP,YFRONT,ZP[1])
P_br=np.array([[1,0,0,0],[0,0,1,0],[0,-1,0,0]],float)          # brackets print standing on their rear ends: (x, z, -y)... rear end down
for name,m,tr in(('bracket-front',front,None),('bracket-rear',rear,None),('front-cap',cap,None)):
    t=T(m); print(f'{name:14s} watertight {t.is_watertight} bodies {len(t.split(only_watertight=False))} vol {t.volume/1000:.1f} cm3 bounds {np.round(t.bounds,2).tolist()}')
    t.export(f'{out}/assembled-{name}.stl')
    v=t.vertices
    if name=='front-cap': q=trimesh.Trimesh(np.c_[v[:,0],v[:,2],yf-v[:,1]],t.faces,process=True)       # front face on the bed
    elif name=='bracket-rear': q=trimesh.Trimesh(np.c_[v[:,0],-v[:,2],v[:,1]],t.faces,process=True)   # rear end on the bed
    else: q=trimesh.Trimesh(np.c_[v[:,0],-v[:,2],v[:,1]],t.faces,process=True)
    q.fix_normals(); q.apply_translation(-q.bounds[0]); q.export(f'{out}/kevin-psu-{name}.stl')
    print(f'               as printed {np.round(q.extents,1).tolist()}')
T(psu).export(f'{out}/ref-psu.stl')
pickle.dump(dict(XP=XP,ZP=ZP,YR=YR,YFRONT=YFRONT,PT=PT,M3_Z=M3_Z,M3_END=M3_END,SLOT_Z=SLOT_Z,M6_U=M6_U,LEN=LEN,LEN_FRONT=LEN_FRONT,XG0=XG0,XG1=XG1,XF=XF,CAP_Z=CAP_Z,BW=BW,yf=yf,x_out=x_out,x_in=x_in,z_lo=z_lo,z_hi=z_hi,BELT_Z=BELT_Z,OLD_OUT=OLD_OUT,OLD_MID=OLD_MID),open(f'{out}/ref.pkl','wb'))
