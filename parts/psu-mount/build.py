"""kevin power supply mount: two end brackets and a front cap for a Mean Well UHP-350 (220 x 62 x 31) beside the bed extrusion.

They take the place of the two supports and the front cover of Aldoale's "UHP-350 Power supply for RatRing V-Minion Slim
Support" (Printables 298752, CC BY-ND, not included here). The owner, 2026-12-26: the supply hangs too low and too near the
Y axis: 15 mm further out, 15 mm up, clear of the Y carriage; 15 mm between the cap and the Y idler for the accelerometer
and its wire; the cap the same shape as the Y idler, without its logo, holes and cutouts; the camera's arm on the cap,
removable, and printable without supports.

The brackets are drawn from scratch. What is kept from his supports so that the owner's hardware and his other covers carry
over: two M6 into the extrusion's side slots through a 6 mm plate, four M3 for the supply through a 5 mm plate 62 tall, 46.4 apart,
and his two 2.8 mm holes in the end of the rear plate.

The supply's four mountings are open 3.3 mm slots in its base, 214 x 46.4 apart, 3 from each end (Mean Well's drawing; his holes
and the first drawing here had them 3.2 from the ends). They are not threaded: a screw goes in from the supply's cover side, as
Mean Well mean it to, and needs a nut. The nuts are held in slots in the plates (issue #24). The supply's DC terminals are at its
front end and their leads leave through that end, so the cap has a chamber in its hidden rear face for them (issue #25).

The front cap is Rat Rig's own Y idler (PP000044 y_idler, CC BY-NC-SA 4.0), moved sideways, solid: its logo, every screw
hole, the belt's slot, the pulley's pocket and the slot for the extrusion are filled (the last as if the extrusion were in it).
It stands in front of the supply's end, beside the idler, the same height, front faces level. The camera's arm is a part of
its own, drawn from scratch, on two screws in the cap's front face, with the three-finger hinge of DJ_Designs' 3DO camera arm
(Printables 608858).

Frame as parts/front-case/build.py: X from the bed extrusion's side face on the front-case side (the supply's side face is
X = -30), Y toward the printer's front, Z up from the extrusions' underside.
usage: build.py outdir ratrig-y_idler.stl
"""
import sys, pickle, numpy as np, trimesh
from manifold3d import Manifold, CrossSection, Mesh
from shapely.geometry import Polygon, Point, box as sbox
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
TERM_Z=(21.0,51.0)                   # where the four DC terminals are, up the supply's end: 17 to 44 from one edge (his drawing),
                                     # so within this whichever way up the supply hangs
LEAD_D=28.0                          # room in front of the supply's end for the leads to turn down (his front cover leaves 19)
YFRONT=IDLER_Y[0]-0.3                # its front end, just behind the cap. His supports hold it 11.3 further forward: the brackets
                                     # stay where they are on the extrusion and the supply moves back by that much
# ---- brackets
T_IN,T_OUT=6.0,5.0                   # plate on the extrusion, plate on the supply
IN_Z=(3.05,52.05)                    # his plate on the extrusion, unchanged
RIB_LO=(ZM-PW/2,ZM-PW/2+4.0)         # lower rib, under the lower M6 head and the supply's lower screws
RIB_MID=(28.0,33.0)                  # middle rib, between the two M6 heads
LEN=25.0                             # along the extrusion
M6_U=12.5                            # the M6 pair, from each bracket's rear end
Y_FB=IDLER_Y[0]-LEN                  # front bracket: 55 to 80, its front end against the cap
Y_RB=Y_FB-184.0                      # rear bracket: -129 to -104 (the M6 pairs are 184 apart, as on his)
END_Z=(ZM-15.0,ZM+15.0)              # his two 2.8 mm holes in the rear plate's end
# ---- front cap
CAP_GAP=15.0                         # between the cap and the idler (the owner: for the accelerometer and its wire)
XC1=IDLER_X[0]-CAP_GAP               # the cap's side toward the idler: -67.2
CAP_DX=XC1-IDLER_X[1]                # their idler moved this far: -72.2
CAP_SCREW_Z=(24.75,36.2)             # two M3 x 35 through the front bracket's length into the cap, one either side of its middle rib
XL=(XP+XC1)/2                        # on this line: -72.1
TONGUE_Z=((17.0,21.0),(42.0,54.0))   # two tongues on the end of the bracket's plate, into grooves in the cap's rear face, clear of the nut slots
# ---- camera arm: a part of its own on the cap's front face (the owner, 2026-12-26: removable, and no supports)
ARM_X=(-95.2,-73.2)                  # across the cap's front face: as near the bed as the flat of that face goes
HINGE=(201.0,112.0)                  # pivot (Y, Z): 73 in front of the face and 14 above the bed's surface. Until 2026-12-26 it was 58
                                     # in front (Y 186), placed for a bed whose front edge stops at Y 143; the bed goes to 157.4
                                     # (tools/checks/travel.py), so the pivot went 15 forward (the owner)
ARM_FOOT=(34.0,60.0)                 # where it sits on the face (Z); the flat of the face ends at 61.5
ARM_SCREW_Z=(43.0,55.0)              # two M3 x 16 through its root into 2.8 mm holes in the cap
ARM_SEAT=4.0                         # plastic under each screw head
ARM_HOLE=12.5                        # depth of those holes
HEEL=50.0                            # as it prints, the hinge's round end leaves the bed at this angle and not at none
FR=7.0; FING=((-7.6,-4.6),(-1.45,1.45),(4.6,7.6)); PIVOT=5.4      # the hinge of DJ_Designs' arm: fingers 14 across, 3.15 gaps at 6.05, M5
TIE=(25.0,55.0)                      # two zip-tie slots through the arm, this far back from the pivot
CH=2.0

def cs(poly):
    out=[]
    for p in getattr(poly,'geoms',[poly]):
        p=orient(p,1.0); out.append(np.asarray(p.exterior.coords)[:-1]); out+=[np.asarray(h.coords)[:-1] for h in p.interiors]
    return CrossSection(out)
def prism_y(poly_xz,y0,y1):          # a polygon in (X, Z) pushed along Y
    return Manifold.extrude(cs(Polygon([(x,-z) for x,z in poly_xz.exterior.coords])),y1-y0).transform(np.array([[1,0,0,0],[0,0,1,y0],[0,-1,0,0]],float))
def prism_x(poly_yz,x0,x1): return Manifold.extrude(cs(poly_yz),x1-x0).transform(np.array([[0,0,1,x0],[1,0,0,0],[0,1,0,0]],float))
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
    ya,yb=(y0,y0+LEN) if front else (YS0,y0+LEN)      # the rear bracket's plate runs back to the supply's rear end
    b=prism_y(sec,y0,y0+LEN)+box(XP,ya,ZP[0],XG0,yb,ZP[1])
    if front:                        # thicker between the two long screws, out to the cap's side, and two tongues on its end
        b=b+box(XG0-0.01,y0,CAP_SCREW_Z[0]-3.25,XC1,y0+LEN,CAP_SCREW_Z[1]+3.0)
        for z0,z1 in TONGUE_Z: b=b+box(XP+0.4,y0+LEN-0.01,z0,XG0-0.4,y0+LEN+3.0,z1)
    for z in SLOT_Z:                 # M6 into the slot, head on the 6 mm plate; a 7 mm way in for a hex key from the supply's side
        b=b-cyl_x(y0+M6_U,z,XF-T_IN-1,XF+1,3.2)-cyl_x(y0+M6_U,z,XP-1,XG1-0.01,3.5)-cyl_x(y0+M6_U,z,XG0+0.01,XG1-0.01,5.6)
    ym=YFRONT-M3_END if front else YS0+M3_END
    yend,sg=(y0+LEN,1.0) if front else (YS0,-1.0)          # the plate's outer end, and which way that is
    for z in M3_Z:                   # M3 x 8 from the supply's cover side, through its slot, into a nut that slides into the plate from its end.
        # The cap closes the front pair's mouths; the rear pair are held by their screws. Flats above and below, a corner leading; the mouth is flared.
        ya,yb=sorted((ym-sg*2.5,yend)); ra,rb=sorted((ym-sg*4.5,ym-sg*4.49))      # the pad runs out in a 45 degree ramp at its inner end,
        b=b+Manifold.batch_hull([box(XG0-0.01,ya,z-4.6,XG0+NUT_PAD,yb,z+4.6),box(XG0-0.01,ra,z-4.6,XG0+0.01,rb,z+4.6)])   # which faces the bed as it prints
        x0,x1=XP+NUT_SKIN,XP+NUT_SKIN+NUT_T
        slot=Manifold.cylinder(NUT_T,NUT_AF/np.sqrt(3),NUT_AF/np.sqrt(3),6).rotate([0,0,90]).rotate([0,90,0]).translate([x0,ym,z])
        ca,cb=sorted((ym,yend+sg*0.5)); slot=slot+box(x0,ca,z-NUT_AF/2,x1,cb,z+NUT_AF/2)
        ma,mb=sorted((yend-sg*1.5,yend-sg*1.49)); na,nb=sorted((yend-sg*0.01,yend+sg*0.5))
        slot=slot+Manifold.batch_hull([box(x0,ma,z-NUT_AF/2,x1,mb,z+NUT_AF/2),box(x0,na,z-NUT_AF/2-0.5,x1,nb,z+NUT_AF/2+0.5)])
        b=b-cyl_x(ym,z,XP-1,XG0+NUT_PAD+1,1.7)-slot
    if front:
        for z in CAP_SCREW_Z: b=b-cyl_y(XL,z,y0-1,y0+LEN+1,1.7)
    else:                            # his two 2.8 mm holes in the plate's rear end, 10 deep
        for z in END_Z: b=b-cyl_y(XP+T_OUT/2,z,YS0-1,YS0+10.0,1.4)
    return b
front=bracket(Y_FB,True); rear=bracket(Y_RB,False)

# ---------------- front cap: their idler, everything filled, moved to stand 15 from the idler
it=trimesh.load(sys.argv[2]); v=it.vertices
it=trimesh.Trimesh(np.c_[-v[:,0]-23.6,128.0-v[:,2],35.75-v[:,1]],it.faces,process=True)       # into this frame (two axes turned over)
idler=Manifold(Mesh(vert_properties=np.asarray(it.vertices,np.float32),tri_verts=np.asarray(it.faces,np.uint32)))
hull=idler.hull()
plugs=Manifold()
for z in SLOT_Z:
    plugs=plugs+cyl_y(-15.0,z,100.0,129.0,7.3)                 # the two M8 through the front
    plugs=plugs+cyl_x(90.0,z,-0.0,5.5,3.7)+cyl_x(90.0,z,-53.0,-30.0,5.6)   # the four M6 through the cheeks
plugs=plugs+box(-41.0,126.4,19.5,-23.0,128.5,52.5)             # the logo
plugs=plugs+cyl_x(116.0,58.5,-53.0,6.0,3.2)+box(-7.0,111.3,54.49,5.5,120.7,67.0)   # the pulley bolt's hole, its nut's slot and the two pockets beside it
plugs=plugs+box(-48.3,80.0,49.0,-34.1,126.5,67.0)              # the belt's slot, back to where it runs out over the cheek, and the pulley's pocket
solid=idler+(plugs^hull)+box(XF,IDLER_Y[0],0,0,IDLER_Y[0]+20.01,60.0)   # and the slot for the 30 x 60 extrusion, filled as the extrusion fills it
left=hull-solid                                                # what is still open is its shape: the two side notches, and slivers along its edges
print('cap: of the hull of their idler %.2f cm3 is left open:'%(left.volume()/1000))
for q in sorted(left.decompose(),key=lambda m:-m.volume())[:6]:
    bb=q.bounding_box(); print('   %7.1f mm3 at X %.1f..%.1f Y %.1f..%.1f Z %.1f..%.1f (their idler\'s X)'%(q.volume(),bb[0],bb[3],bb[1],bb[4],bb[2],bb[5]))
cap=solid.translate([CAP_DX,0,0])
for z in CAP_SCREW_Z: cap=cap-cyl_y(XL,z,IDLER_Y[0]-1,IDLER_Y[0]+12.0,1.4)        # 2.8 mm holes for the two long M3
for z0,z1 in TONGUE_Z: cap=cap-box(XP+0.15,IDLER_Y[0]-1,z0-0.25,XG0-0.15,IDLER_Y[0]+3.3,z1+0.25)
# a chamber in the rear face for the DC leads (issue #25): the supply's end is 0.3 behind this face and its leads come out of that end.
# It is as wide as the supply is thick less 1.5 on the bracket's side, reaches from under the cap to 5 above the highest terminal,
# and is open below, where the leads leave toward the front case under the idler. Front, top and both sides are untouched.
CHAMBER=(XP-PT-0.5,IDLER_Y[0]-1,-1.0,XP-1.5,IDLER_Y[0]+LEAD_D,TERM_Z[1]+5.0)
cap=cap-box(*CHAMBER)

# ---------------- the camera's arm: a part of its own
# From the side it is one outline: the edge that faces forward and down runs straight from the foot on the cap to the hinge.
# It prints lying on that edge with the hinge's pin level. Nothing leans over the bed and nothing hangs: the foot and the
# upper edge face up, the screws' tunnels and the pin's hole are round holes, the fingers' gaps are upright slots.
hy,hz=HINGE; P_=np.array([hy,hz]); F0=np.array([IDLER_Y[1],ARM_FOOT[0]]); R0=np.array([IDLER_Y[1],ARM_FOOT[1]])
v=P_-F0; beta=np.arctan2(v[1],v[0])-np.arcsin(FR/np.linalg.norm(v))         # the lower edge: from the foot, touching the hinge's round end
e=np.array([np.cos(beta),np.sin(beta)]); nb=np.array([np.sin(beta),-np.cos(beta)])      # along that edge; out of it (down, as it prints)
h=np.radians(HEEL); Q=P_+FR*nb+(FR*np.sin(h)-FR*(1-np.cos(h))/np.tan(h))*e   # a heel under the round end: where its 50 degree tangent meets the edge
arm_p=unary_union([Polygon([tuple(F0),tuple(R0),tuple(Q)]),Point(hy,hz).buffer(FR,96)]).convex_hull
ax0,ax1=ARM_X; xm=(ax0+ax1)/2
arm=Manifold.batch_hull([prism_x(arm_p.buffer(-CH,join_style=2),ax0,ax1),prism_x(arm_p,ax0+CH,ax1-CH)])
d=P_-(F0+R0)/2; d=d/np.linalg.norm(d); n=np.array([d[1],-d[0]]); far=lambda a,b: tuple(P_+a*d+b*n)
cut=FR+1.6
gapp=Point(hy,hz).buffer(cut,48).union(Polygon([far(-cut,60),far(-cut,-60),far(60,-60),far(60,60)]))
for a,b in((ax0-3,xm+FING[0][0]),(xm+FING[0][1],xm+FING[1][0]),(xm+FING[1][1],xm+FING[2][0]),(xm+FING[2][1],ax1+3)): arm=arm-prism_x(gapp,a,b)
arm=arm-cyl_x(hy,hz,ax0-3,ax1+3,PIVOT/2)
up=-nb; rp=PIVOT/2; s45=np.sqrt(0.5)                             # the pin's hole lies level as it prints: a pointed top, not a round one that sags
arm=arm-prism_x(Polygon([tuple(P_+rp*s45*(e+up)),tuple(P_+rp*np.sqrt(2)*up),tuple(P_+rp*s45*(up-e))]),ax0-3,ax1+3)
for a in TIE:                        # 4 wide, 2 tall, with a pointed roof as it prints, so the roof is two 45 degree walls and not a bridge
    arm=arm-prism_x(Polygon([far(-a-2.0,1.0),far(-a+2.0,1.0),far(-a+2.0,-1.0),far(-a,-3.0),far(-a-2.0,-1.0)]),ax0-3,ax1+3)
for z in ARM_SCREW_Z:                # M3 from the front: a 3.4 hole, the head on a seat 4 from the cap, in a 6.2 tunnel out to the lower edge
    arm=arm-cyl_y(xm,z,IDLER_Y[1]-1,IDLER_Y[1]+ARM_SEAT+0.01,1.7)-cyl_y(xm,z,IDLER_Y[1]+ARM_SEAT,IDLER_Y[1]+60.0,3.1)
    cap=cap-cyl_y(xm,z,IDLER_Y[1]-ARM_HOLE,IDLER_Y[1]+1,1.4)                  # and a 2.8 mm hole in the cap's front face

out=sys.argv[1]
psu=box(XP-PT,YS0,ZP[0],XP,YFRONT,ZP[1])
# as printed. Every turn below is a turn, not a mirror: checked with the determinant
TURN={'bracket-front':np.array([[1,0,0],[0,0,-1],[0,1,0]],float),    # rear end on the bed
      'bracket-rear': np.array([[1,0,0],[0,0,1],[0,-1,0]],float),    # front end on the bed, the plate's long end up
      'front-cap':    np.array([[1,0,0],[0,0,1],[0,-1,0]],float),    # front face on the bed, as their idler prints
      'cap-camera-arm':np.array([[1,0,0],[0,np.cos(beta),np.sin(beta)],[0,-np.sin(beta),np.cos(beta)]],float)}   # lying on its lower edge
for name,m in(('bracket-front',front),('bracket-rear',rear),('front-cap',cap),('cap-camera-arm',arm)):
    t=T(m); print(f'{name:17s} watertight {t.is_watertight} bodies {len(t.split(only_watertight=False))} vol {t.volume/1000:.1f} cm3 bounds {np.round(t.bounds,2).tolist()}')
    t.export(f'{out}/assembled-{name}.stl')
    R=TURN[name]; assert abs(np.linalg.det(R)-1)<1e-9
    q=trimesh.Trimesh(t.vertices@R.T,t.faces,process=True); q.apply_translation(-q.bounds[0]); assert abs(q.volume-t.volume)<1e-3*abs(t.volume)
    q.export(f'{out}/kevin-psu-{name}.stl'); print(f'                  as printed {np.round(q.extents,1).tolist()}')
T(idler).export(f'{out}/ref-idler.stl'); T(psu).export(f'{out}/ref-psu.stl')
pickle.dump(dict(XP=XP,ZP=ZP,YS0=YS0,YFRONT=YFRONT,PT=PT,M3_Z=M3_Z,M3_END=M3_END,SLOT_Z=SLOT_Z,M6_U=M6_U,LEN=LEN,Y_FB=Y_FB,Y_RB=Y_RB,XG0=XG0,XG1=XG1,XF=XF,
                 CAP_SCREW_Z=CAP_SCREW_Z,XL=XL,XC1=XC1,CAP_DX=CAP_DX,HINGE=HINGE,xm=xm,ARM_X=(ax0,ax1),BELT_Z=BELT_Z,OLD_OUT=OLD_OUT,OLD_MID=OLD_MID,beta=beta,ARM_SCREW_Z=ARM_SCREW_Z,ARM_SEAT=ARM_SEAT,ARM_HOLE=ARM_HOLE,FACE=IDLER_Y[1],NUT_SKIN=NUT_SKIN,NUT_T=NUT_T,NUT_PAD=NUT_PAD,CHAMBER=CHAMBER,TERM_Z=TERM_Z,LEAD_D=LEAD_D),open(f'{out}/ref.pkl','wb'))
