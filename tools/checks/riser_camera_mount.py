"""Checks of parts/riser-camera-mount: the part itself, its place on the Z riser, the spool in front of it, the housing
turning in it, what moves near it, what it can see.
usage: riser_camera_mount.py out/riser-camera-mount-build [Body_x1.stl "[a]_Cover_x1 OV5640 Ratrig.stl" [spool_holder_front_mount.stl]]
The optional files are not in this repository: Biny's tray and cover (Printables 763681) and DJ_Designs' spool holder
(Printables 548546). Without the first two the housing is taken as a prism of its cross-section's outline, read from those
files; without the third the holder is taken as the box it fills, read from that file.
Exits non-zero if a line that must be 0 is not."""
import sys, pickle, numpy as np, trimesh
from manifold3d import Manifold, Mesh, CrossSection
out=sys.argv[1]; r=pickle.load(open(out+'/ref.pkl','rb')); bad=0
def M_(t): return Manifold(Mesh(vert_properties=np.asarray(t.vertices,np.float32),tri_verts=np.asarray(t.faces,np.uint32)))
def box(x0,y0,z0,x1,y1,z1): return Manifold.cube([x1-x0,y1-y0,z1-z0]).translate([x0,y0,z0])
def cyl_z(x,y,z0,z1,rad): return Manifold.cylinder(z1-z0,rad,rad,96).translate([x,y,z0])
def cyl_y(x,z,y0,y1,rad): return Manifold.cylinder(y1-y0,rad,rad,96).rotate([-90,0,0]).translate([x,y0,z])
def V(a,b): return (a^b).volume()
def must0(what,v):
    global bad
    print('  %-86s %.3f mm3%s'%(what,v,'' if v<1e-3 else '   <-- NOT 0')); bad+=v>=1e-3
t=trimesh.load(out+'/assembled-riser-camera-mount.stl',process=True); P=M_(t)
SX,AX,AY=r['SLOT_X'],r['AXIS_X'],r['AXIS_Y']; (la,lb),(ua,ub)=r['LUG_Z']; FY=r['FACE_Y']; PT=r['PLATE_T']; SPOOL_Y=r['SPOOL_Y']
WORK=(0,25)                            # the turn the mount is drawn for: square to the riser to 25 degrees back
print('1. The part')
print('  closed %s, bodies %d, %.2f cm3, %s mm in the case frame'%(t.is_watertight,len(t.split(only_watertight=False)),t.volume/1000,np.round(t.extents,2).tolist()))
bad+=not(t.is_watertight and len(t.split(only_watertight=False))==1)
# as printed: case Y is up. Faces that look straight down above the bed, and those steeper than 45 degrees from upright
n=t.face_normals; a=t.area_faces; c=t.triangles_center
flat=(n[:,1]<-0.999)&(c[:,1]>FY+0.01); steep=(n[:,1]<-0.7071)&~flat&(c[:,1]>FY+0.01)
print('  as printed (riser face down): flat overhang %.1f mm2 (the window\'s top is %.1f x %.1f = %.1f, a bridge %.1f long); steeper than 45 deg %.1f mm2 (the tops of the %.1f and %.1f holes on their side)'%(a[flat].sum(),r['WIN_H'],r['LUG_T'],r['WIN_H']*r['LUG_T'],r['WIN_H'],a[steep].sum(),r['PIVOT_D'],r['CBORE_D']))
print('2. Plastic left round the holes (a shell of that thickness round each hole, less the part: 0 means the shell is all plastic)')
def shell(hole_outer,hole,keep): return ((hole_outer-hole)^keep)
lugs=box(AX-20,FY,la,SX+20,AY+20,lb)+box(AX-20,FY,ua,SX+20,AY+20,ub)
for nm,z0,z1 in(('lower',la,la+r['CBORE_DEPTH']),('upper',ub-r['CBORE_DEPTH'],ub)):
    s=shell(cyl_z(AX,AY,z0,z1,r['CBORE_D']/2+2.0),cyl_z(AX,AY,z0-1,z1+1,r['CBORE_D']/2),lugs)
    must0('2.0 mm round the %s counterbore'%nm,(s-P).volume())
s=shell(cyl_z(AX,AY,la,ub,r['PIVOT_D']/2+2.0),cyl_z(AX,AY,la-1,ub+1,r['CBORE_D']/2),lugs); must0('2.0 mm round both 3.3 mm holes',(s-P).volume())
plate=box(SX-20,FY,r['Z0']-1,SX+20,FY+PT,r['Z0']+r['LEN']+1)
for z in r['M6_Z']:
    s=shell(cyl_y(SX,z,FY,FY+PT,r['M6_D']/2+3.0),cyl_y(SX,z,FY-1,FY+PT+1,r['M6_D']/2),plate); must0('3.0 mm round the M6 hole at Z %.1f'%z,(s-P).volume())
win=box(r['WIN_X'][0]-2.0,r['WIN_Y'][0]-2.0,la,r['WIN_X'][1]+2.0,r['WIN_Y'][1]+2.0,lb)-box(r['WIN_X'][0],r['WIN_Y'][0],la-1,r['WIN_X'][1],r['WIN_Y'][1],lb+1)
must0('2.0 mm round the cable\'s window',(win-P).volume())
print('  under each M3 head %.1f mm of lug; between the window and the counterbore %.2f mm; lug above the window %.2f mm, below it %.2f mm'%(r['LUG_T']-r['CBORE_DEPTH'],r['WIN_X'][0]-AX-r['CBORE_D']/2,r['LUG_TOP']-r['WIN_Y'][1],r['WIN_Y'][0]-FY))
print('3. On the frame (numbers of docs/frame-geometry.md)')
riser=box(115,-30,0,175,0,345); cplate=box(55,0,0,145,3,90)
heads=cyl_y(130,75,3,9,5)+cyl_y(130,45,3,9,5)+cyl_y(70,15,3,9,5)+cyl_y(100,15,3,9,5)+cyl_y(130,15,3,9,5)
fcase=box(0,0,0,139.5,127.4,66.6); zcap=box(115,-40,295,182.4,4.9,367)
must0('x the riser',V(P,riser)); must0('x the corner plate',V(P,cplate)); must0('x the corner plate\'s five M6 heads',V(P,heads)); must0('x the front case and screen plate (as a box to Z 66.6)',V(P,fcase)); must0('x the Z cap',V(P,zcap))
b=t.bounds
print('  lies on the riser\'s face: Y %.2f; the plate on the face X %.1f..%.1f; the lugs reach X %.2f, %.2f mm beyond the face\'s edge nearer the bed (X 115); above the corner plate by %.1f mm; below the Z cap by %.1f mm'%(b[0][1],r['PLATE_X'][0],r['PLATE_X'][1],b[0][0],115-b[0][0],b[0][2]-90,295-b[1][2]))
print('  slot at X 130 (the corner plate\'s two upper screws are in it): both M6 at X %.1f; an M6 x 12 through the %.1f mm plate goes %.1f mm into the slot'%(SX,PT,12-PT))
m6=cyl_y(SX,r['M6_Z'][0],FY+PT,FY+PT+6,5)+cyl_y(SX,r['M6_Z'][1],FY+PT,FY+PT+6,5)
must0('the two M6 heads (10 x 6) x the mount',V(m6,P))
print('  each M6 head\'s edge to its lug: %.1f mm; to the plate\'s end: %.1f mm; each M3 is %.1f mm to the side of its M6 head'%(min(la-r['M6_Z'][0],r['M6_Z'][1]-ub)-5,min(r['M6_Z'][0]-r['Z0'],r['Z0']+r['LEN']-r['M6_Z'][1])-5,SX-5-(AX+2.75)))
# ---- the housing: Biny's two meshes, or a prism of their cross-section's outline about the axis (u across the lens, w along it)
zc=lb+r['GAP']/2
OUTLINE=[(-3.6,-5.26),(-5.62,-3.17),(-7.9,-0.18),(-7.9,5.68),(-7.75,6.89),(-7.31,8.04),(-6.6,9.04),(-5.9,9.75),(5.9,9.75),(6.6,9.04),(7.31,8.04),(7.75,6.89),(7.9,5.68),(7.9,-0.18),(5.62,-3.17),(3.6,-5.26)]
def axes(psi): return np.array([-np.cos(psi),-np.sin(psi)]),np.array([np.sin(psi),-np.cos(psi)])     # f: where the lens looks, l: across it
real=len(sys.argv)>3
if real:
    body=trimesh.load(sys.argv[2],process=True); cover=trimesh.load(sys.argv[3],process=True)
    def placed(mesh,kind,psi):
        v=np.asarray(mesh.vertices,float); f,l=axes(psi)
        if kind=='cover': x=v[:,0]-100.0; u=-(v[:,1]-100.0); w=9.75-v[:,2]       # lens face 9.75 in front of the axis
        else:             x=v[:,0]+0.57;  u=v[:,1];          w=v[:,2]+6.74       # the tray's open side towards the lens
        xy=np.outer(u,l)+np.outer(w,f)
        return Manifold(Mesh(vert_properties=np.c_[AX+xy[:,0],AY+xy[:,1],zc-x].astype(np.float32),tri_verts=np.asarray(mesh.faces,np.uint32)))
    def housing(deg): return placed(cover,'cover',np.radians(deg))+placed(body,'tray',np.radians(deg))
    HLEN=cover.extents[0]
else:
    HLEN=82.5
    def housing(deg):
        f,l=axes(np.radians(deg)); o=np.array(OUTLINE); xy=np.outer(o[:,0],l)+np.outer(o[:,1],f)+[AX,AY]
        if (xy[:,0]*np.roll(xy[:,1],-1)-np.roll(xy[:,0],-1)*xy[:,1]).sum()<0: xy=xy[::-1]          # counter-clockwise
        return Manifold.extrude(CrossSection([xy.tolist()]),HLEN).translate([0,0,zc-HLEN/2])
turns={d:housing(d) for d in range(-45,61)}
work=[turns[d] for d in range(WORK[0],WORK[1]+1)]
hb=np.array([h.bounding_box() for h in work]); HX0,HY0,HX1,HY1=hb[:,0].min(),hb[:,1].min(),hb[:,3].max(),hb[:,4].max()
print('4. The spool in front (DJ_Designs\' holder, Printables 548546, read from his file)')
print('  his holder: two M6 20 mm apart in the face\'s other slot (X 160); it covers X 147.0..200.0 of the face and beyond, 49.5 mm of height; the spool rides two rods centred on X 185.0,')
print('  between a face at Y %.1f and a lip 76 mm further out. A 200 mm spool so covers X 85..285 from Y %.1f forward: at X 130, %.1f mm above and below its centre. How high the holder sits is not known'%(SPOOL_Y,SPOOL_Y,np.sqrt(100**2-55**2)))
slab=box(85,SPOOL_Y,la-80,285,SPOOL_Y+76,ub+80)
must0('mount and M6 heads x a spool at any height (Y >= %.1f over X 85..285)'%SPOOL_Y,V(P+m6,slab))
must0('the housing, turned %d..%d deg in 1 deg steps, x a spool at any height (largest)'%WORK,max(V(h,slab) for h in work))
print('  to a spool\'s flange: from the lugs %.2f mm, from the M6 heads %.2f mm, from the housing %.2f mm (turned %d..%d deg)'%(SPOOL_Y-b[1][1],SPOOL_Y-(FY+PT+6),SPOOL_Y-HY1,WORK[0],WORK[1]))
if len(sys.argv)>4:
    dj=trimesh.load(sys.argv[4],force='mesh'); dj=max(dj.split(only_watertight=False),key=lambda m:abs(m.volume)); v=np.asarray(dj.vertices,float)
    cv=np.c_[-0.5-v[:,0],-41.2-v[:,1],v[:,2]]; cv[:,2]+=(r['Z0']+r['LEN']/2)-(cv[:,2].min()+cv[:,2].max())/2          # into the case frame, at the mount's own height
    H=Manifold(Mesh(vert_properties=cv.astype(np.float32),tri_verts=np.asarray(dj.faces,np.uint32)))
    print('  his file in the case frame: X %.2f..%.2f, Y %.2f..%.2f'%(cv[:,0].min(),cv[:,0].max(),cv[:,1].min(),cv[:,1].max()))
else:
    H=box(146.97,0,r['Z0']+r['LEN']/2-24.75,199.97,102.0,r['Z0']+r['LEN']/2+24.75)
must0('his holder at the mount\'s own height x mount, M6 heads and housing (largest)',max(V(H,P+m6+h) for h in work))
print('  between his holder and the mount at the same height: %.2f mm'%min(H.min_gap(P+m6,30.0),min(H.min_gap(h,30.0) for h in work[::5])))
print('5. The housing turning between the lugs (0 deg: the lens square to the riser, along its face towards the bed; + turns it back, towards the nozzle\'s line)')
if real: print('  Biny\'s files: cover %.2f long between lugs %.2f apart (%.2f each end); tray %.2f long between ears %.2f apart'%(cover.extents[0],r['GAP'],(r['GAP']-cover.extents[0])/2,body.extents[0],cover.extents[0]-2*1.9))
solid=P+m6+riser
must0('%s, turned %d..%d deg in 1 deg steps, x mount, M6 heads and riser (largest)'%('cover and tray' if real else 'the housing\'s outline',WORK[0],WORK[1]),max(V(h,solid) for h in work))
free=[d for d in sorted(turns) if V(turns[d],solid)<1e-3]; lo=hi=0
while lo-1 in free: lo-=1
while hi+1 in free: hi+=1
def end(d,last): return 'at least %d deg (the test stops there)'%d if d==last else '%d deg, where it meets the riser or the plate'%d
print('  it turns free from %s, to %s'%(end(lo,-45),end(hi,60)))
print('  over %d..%d deg, nearest to the riser %.2f mm, to the plate\'s edge %.2f mm, to the M6 heads %.2f mm; the housing fills X %.2f..%.2f, Y %.2f..%.2f'%(WORK[0],WORK[1],min(h.min_gap(riser,5.0) for h in work),r['PLATE_X'][0]-HX1,min(h.min_gap(m6,30.0) for h in work[::5]),HX0,HX1,HY0,HY1))
if real:
    h0=np.array(turns[0].bounding_box()); print('  cable end down: cover Z %.2f..%.2f between lug faces Z %.2f and %.2f; nearest the cover comes to the lugs %.2f mm, the gap at each end'%(h0[2],h0[5],lb,ua,min(h.min_gap(P,5.0) for h in work[::5])))
print('6. What moves near it (Squirrelbrain\'s model with the carriage at X max; every part taken at every height and at every X below that)')
tool=[('X endstop module',113.5,-72.8,-45.8),('his duct',109.3,-73.6,-23.5),('extruder',104.3,-46.3,-15.8),('carriage front',97.5,-46.3,-11.3),('hotend fan',95.5,-16.3,-6.3),('a screw head',94.2,-26.3,-3.3),('accelerometer board',92.1,-11.3,-9.7),('his probe',51.5,-28.3,-2.3)]
T_=None
for nm,x1,y0,y1 in tool:
    bx=box(-200,y0,0,x1,y1,400); T_=bx if T_ is None else T_+bx
bed=box(-200,-200,0,77.5,200,98.2)
must0('mount and housing (turned %d..%d deg) x the toolhead\'s parts'%WORK,max(V(T_,P+h) for h in work))
must0('mount and housing x the bed and all under it (X to 77.5, Z to 98.2)',max(V(bed,P+h) for h in work))
print('  nearest to the toolhead\'s parts %.2f mm; to the bed %.2f mm'%(min(T_.min_gap(P+h,60.0) for h in work[::5]),min(bed.min_gap(P+h,60.0) for h in work[::5])))
print('  the LED strip\'s slot, in the riser\'s side facing the bed, is Y -19..-11 (8 mm about Y -15): mount and housing stay at Y >= %.2f, %.2f mm in front of it'%(min(HY0,b[0][1]),min(HY0,b[0][1])+11))
print('7. What the lens sees (cable end down; lens 9.75 mm in front of the axis; bed surface Z 98.2; nozzle line Y -29.9; print space X -104.5..75.5, Z to 278.2)')
lz=zc-1.42
def look(pt):
    psi=np.arctan2(AY-pt[1],AX-pt[0])
    for _ in range(4):
        L=np.array([AX-9.75*np.cos(psi),AY-9.75*np.sin(psi),lz]); psi=np.arctan2(L[1]-pt[1],L[0]-pt[0])
    d=np.hypot(L[0]-pt[0],L[1]-pt[1]); return np.degrees(psi),np.degrees(np.arctan2(pt[2]-lz,d)),d,L
print('  lens centre at Z %.1f, %.1f mm above the bed'%(lz,lz-98.2))
for nm,pt in(('the bed under the nozzle, middle of X',(-14.5,-29.9,98.2)),('the bed\'s near edge on the nozzle line',(75.5,-29.9,98.2)),('the bed\'s far edge on the nozzle line',(-104.5,-29.9,98.2)),('the top of the print space, middle of X',(-14.5,-29.9,278.2)),('a 50 mm tall print\'s top, middle of X',(-14.5,-29.9,148.2))):
    p,e,d,L=look(pt); print('  %-44s turned %5.1f deg back from square to the riser, %+6.1f deg from level, %5.0f mm away'%(nm,p,e,d))
p,e,d,L=look((-14.5,-29.9,98.2))
print('  turned to the bed under the nozzle (%.1f deg) the lens is at X %.1f, Y %.1f: %.1f mm beyond the riser\'s side face, so the riser is behind it;'%(p,L[0],L[1],115-L[0]))
print('  a spool\'s flange, where it is nearest (X 85, at the spool\'s own height), is %.0f deg forward of square: %.0f deg off the lens\'s line'%(np.degrees(np.arctan2(SPOOL_Y-L[1],L[0]-85)),np.degrees(np.arctan2(SPOOL_Y-L[1],L[0]-85))+p))
print('\n%d line(s) that must be 0 are not'%bad if bad else '\n0 faults')
sys.exit(1 if bad else 0)
