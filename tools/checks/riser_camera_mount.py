"""Checks of parts/riser-camera-mount: the part itself, its place on the Z riser, the housing turning in it, what it can see.
usage: riser_camera_mount.py out/riser-camera-mount-build [Body_x1.stl "[a]_Cover_x1 OV5640 Ratrig.stl"]
The two optional files are Biny's (Printables 763681), not in this repository. Without them the housing is taken as the
cylinder its corners sweep (12.55 mm about the axis, read from those files). Exits non-zero if a line that must be 0 is not."""
import sys, pickle, numpy as np, trimesh
from manifold3d import Manifold, Mesh
out=sys.argv[1]; r=pickle.load(open(out+'/ref.pkl','rb')); bad=0
def M_(t): return Manifold(Mesh(vert_properties=np.asarray(t.vertices,np.float32),tri_verts=np.asarray(t.faces,np.uint32)))
def box(x0,y0,z0,x1,y1,z1): return Manifold.cube([x1-x0,y1-y0,z1-z0]).translate([x0,y0,z0])
def cyl_z(x,y,z0,z1,rad): return Manifold.cylinder(z1-z0,rad,rad,96).translate([x,y,z0])
def cyl_y(x,z,y0,y1,rad): return Manifold.cylinder(y1-y0,rad,rad,96).rotate([-90,0,0]).translate([x,y0,z])
def V(a,b): return (a^b).volume()
def must0(what,v):
    global bad
    print('  %-74s %.3f mm3%s'%(what,v,'' if v<1e-3 else '   <-- NOT 0')); bad+=v>=1e-3
t=trimesh.load(out+'/assembled-riser-camera-mount.stl',process=True); P=M_(t)
X,AY=r['SLOT_X'],r['AXIS_Y']; (la,lb),(ua,ub)=r['LUG_Z']; FY=r['FACE_Y']; PT=r['PLATE_T']
print('1. The part')
print('  closed %s, bodies %d, %.2f cm3, %s mm in the case frame'%(t.is_watertight,len(t.split(only_watertight=False)),t.volume/1000,np.round(t.extents,2).tolist()))
bad+=not(t.is_watertight and len(t.split(only_watertight=False))==1)
# as printed: case Y is up. Faces that look straight down above the bed, and those steeper than 45 degrees from upright
n=t.face_normals; a=t.area_faces; c=t.triangles_center
flat=(n[:,1]<-0.999)&(c[:,1]>FY+0.01); steep=(n[:,1]<-0.7071)&~flat&(c[:,1]>FY+0.01)
print('  as printed (riser face down): flat overhang %.1f mm2 (the window\'s top is %.1f x %.1f = %.1f, a bridge %.1f long); steeper than 45 deg %.1f mm2 (the tops of the %.1f and %.1f holes on their side)'%(a[flat].sum(),r['WIN_W'],r['LUG_T'],r['WIN_W']*r['LUG_T'],r['WIN_W'],a[steep].sum(),r['PIVOT_D'],r['CBORE_D']))
print('2. Plastic left round the holes (a shell of that thickness round each hole, less the part: 0 means the shell is all plastic)')
def shell(hole_outer,hole,keep): return ((hole_outer-hole)^keep)
lugs=box(X-20,FY+PT,la,X+20,AY+20,lb)+box(X-20,FY+PT,ua,X+20,AY+20,ub)
for nm,z0,z1 in(('lower',la,la+r['CBORE_DEPTH']),('upper',ub-r['CBORE_DEPTH'],ub)):
    s=shell(cyl_z(X,AY,z0,z1,r['CBORE_D']/2+2.0),cyl_z(X,AY,z0-1,z1+1,r['CBORE_D']/2),lugs)
    must0('2.0 mm round the %s counterbore'%nm,(s-P).volume())
s=shell(cyl_z(X,AY,la,ub,r['PIVOT_D']/2+2.0),cyl_z(X,AY,la-1,ub+1,r['CBORE_D']/2),lugs); must0('2.0 mm round both 3.3 mm holes',(s-P).volume())
plate=box(X-20,FY,r['Z0']-1,X+20,FY+PT,r['Z0']+r['LEN']+1)
for z in r['M6_Z']:
    s=shell(cyl_y(X,z,FY,FY+PT,r['M6_D']/2+3.0),cyl_y(X,z,FY-1,FY+PT+1,r['M6_D']/2),plate); must0('3.0 mm round the M6 hole at Z %.1f'%z,(s-P).volume())
print('  under each M3 head %.1f mm of lug; between the window and the counterbore %.2f mm; between the window and the plate %.2f mm'%(r['LUG_T']-r['CBORE_DEPTH'],AY-r['CBORE_D']/2-r['WIN_Y'][1],r['WIN_Y'][0]-(FY+PT)))
print('3. On the frame (numbers of docs/frame-geometry.md)')
riser=box(115,-30,0,175,0,345); cplate=box(55,0,0,145,3,90)
heads=cyl_y(130,75,3,9,5)+cyl_y(130,45,3,9,5)+cyl_y(70,15,3,9,5)+cyl_y(100,15,3,9,5)+cyl_y(130,15,3,9,5)
fcase=box(0,0,0,139.5,127.4,66.6); zcap=box(115,-40,295,182.4,4.9,367)
must0('x the riser',V(P,riser)); must0('x the corner plate',V(P,cplate)); must0('x the corner plate\'s five M6 heads',V(P,heads)); must0('x the front case and screen plate (as a box to Z 66.6)',V(P,fcase)); must0('x the Z cap',V(P,zcap))
b=t.bounds
print('  lies on the riser\'s face: Y %.2f; on the face\'s width X 115..175: X %.1f..%.1f; above the corner plate by %.1f mm; below the Z cap by %.1f mm'%(b[0][1],b[0][0],b[1][0],b[0][2]-90,295-b[1][2]))
print('  slot at X 130 (the corner plate\'s two upper screws are in it): both M6 at X %.1f; an M6 x 12 through the %.1f mm plate goes %.1f mm into the slot'%(X,PT,12-PT))
m6=cyl_y(X,r['M6_Z'][0],FY+PT,FY+PT+6,5)+cyl_y(X,r['M6_Z'][1],FY+PT,FY+PT+6,5)
must0('the two M6 heads (10 x 6) x the mount',V(m6,P))
print('  each M6 head\'s edge to its lug: %.1f mm; to the plate\'s end: %.1f mm; an M3 x 8 from beyond each lug passes %.1f mm in front of the M6 head'%(min(la-r['M6_Z'][0],r['M6_Z'][1]-ub)-5,min(r['M6_Z'][0]-r['Z0'],r['Z0']+r['LEN']-r['M6_Z'][1])-5,AY-2.75-(FY+PT+6)))
arm=box(120,0,158,201,18,198)
print('  NOT KEVIN\'S: Squirrelbrain\'s own spool arm in his machine model (X 120..201, Y 0..18, Z 158..198) x the mount as drawn: %.1f mm3. kevin has DJ_Designs\' holder; where it sits on this face is not known'%V(P,arm))
print('4. The housing turning between the lugs')
zc=lb+r['GAP']/2
if len(sys.argv)>3:
    body=trimesh.load(sys.argv[2],process=True); cover=trimesh.load(sys.argv[3],process=True)
    print('  Biny\'s files: cover %.2f long between lugs %.2f apart (%.2f each end); tray %.2f long between ears %.2f apart'%(cover.extents[0],r['GAP'],(r['GAP']-cover.extents[0])/2,body.extents[0],cover.extents[0]-2*1.9))
    def place(mesh,kind,psi):
        v=np.asarray(mesh.vertices,float); f=np.array([-np.cos(psi),-np.sin(psi)]); l=np.array([np.sin(psi),-np.cos(psi)])
        if kind=='cover': x=v[:,0]-100.0; u=-(v[:,1]-100.0); w=9.75-v[:,2]       # lens face 9.75 in front of the axis
        else:             x=v[:,0]+0.57;  u=v[:,1];          w=v[:,2]+6.74       # the tray's open side towards the lens
        xy=np.outer(u,l)+np.outer(w,f)
        return Manifold(Mesh(vert_properties=np.c_[X+xy[:,0],AY+xy[:,1],zc-x].astype(np.float32),tri_verts=np.asarray(mesh.faces,np.uint32)))
    worst=0; near=1e9
    solid=P+m6+riser
    for d in range(0,360,5):
        h=place(cover,'cover',np.radians(d))+place(body,'tray',np.radians(d)); worst=max(worst,V(h,solid)); near=min(near,h.min_gap(solid,5.0))
    must0('cover and tray, turned through 360 deg in 5 deg steps, x mount, M6 heads and riser (largest)',worst)
    print('  nearest they come to any of them: %.2f mm'%near)
    h0=place(cover,'cover',0.0); hb=np.array(h0.bounding_box()); print('  cable end down, lens towards the bed: cover Z %.2f..%.2f between lug faces Z %.2f and %.2f'%(hb[2],hb[5],lb,ua))
    LENS_OFF=-1.42
else:
    sweep=cyl_z(X,AY,lb+0.1,ua-0.1,12.55); must0('the 12.55 mm cylinder the housing\'s corners sweep x mount, M6 heads and riser',V(sweep,P+m6+riser))
    print('  from the cylinder to the plate: %.2f mm'%(r['AXIS_OFF']-12.55)); LENS_OFF=-1.42
print('5. What moves near it')
print('  the bed reaches X 77.5 and the toolhead\'s parts stay behind Y -2.3 and below X 115 (his model at X max); the mount is at X >= %.1f, Y >= %.1f: nothing that moves comes to it'%(b[0][0],b[0][1]))
print('6. What the lens sees (cable end down; lens 9.75 mm in front of the axis; bed surface Z 98.2; nozzle line Y -29.9; print space X -104.5..75.5, Z to 278.2)')
lz=zc+LENS_OFF
def look(pt):
    psi=np.arctan2(AY-pt[1],X-pt[0])
    for _ in range(4):
        L=np.array([X-9.75*np.cos(psi),AY-9.75*np.sin(psi),lz]); psi=np.arctan2(L[1]-pt[1],L[0]-pt[0])
    d=np.hypot(L[0]-pt[0],L[1]-pt[1]); return np.degrees(psi),np.degrees(np.arctan2(pt[2]-lz,d)),d
print('  lens centre at Z %.1f, %.1f mm above the bed'%(lz,lz-98.2))
for nm,pt in(('the bed under the nozzle, middle of X',(-14.5,-29.9,98.2)),('the bed\'s near edge on the nozzle line',(75.5,-29.9,98.2)),('the bed\'s far edge on the nozzle line',(-104.5,-29.9,98.2)),('the top of the print space, middle of X',(-14.5,-29.9,278.2)),('a 50 mm tall print\'s top, middle of X',(-14.5,-29.9,148.2))):
    p,e,d=look(pt); print('  %-44s turned %5.1f deg back from square to the riser, %+6.1f deg from level, %5.0f mm away'%(nm,p,e,d))
print('\n%d line(s) that must be 0 are not'%bad if bad else '\n0 faults')
sys.exit(1 if bad else 0)
