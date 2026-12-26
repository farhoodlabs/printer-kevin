"""Power supply brackets, front cap and the camera arm on the cap: clashes, screws and tool access, camera tilt, overhangs.
Booleans only, one thread, about a minute.
usage: psu_mount.py build-dir      (build-dir is what parts/psu-mount/build.py wrote)
The frame, belt, carriage and bed are boxes with the numbers of docs/frame-geometry.md and parts/psu-mount/README.md."""
import os; REPO=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import sys, pickle, numpy as np, trimesh, warnings
warnings.filterwarnings('ignore')
from manifold3d import Manifold, Mesh
def M_(t): return Manifold(Mesh(vert_properties=np.asarray(t.vertices,np.float32),tri_verts=np.asarray(t.faces,np.uint32)))
def box(x0,y0,z0,x1,y1,z1): return Manifold.cube([x1-x0,y1-y0,z1-z0]).translate([x0,y0,z0])
def cyl_x(y,z,x0,x1,r): return Manifold.cylinder(x1-x0,r,r,48).rotate([0,90,0]).translate([x0,y,z])
def cyl_y(x,z,y0,y1,r): return Manifold.cylinder(y1-y0,r,r,48).rotate([-90,0,0]).translate([x,y0,z])
V=lambda a,c:(a^c).volume()
d=sys.argv[1]+'/'; r=pickle.load(open(d+'ref.pkl','rb'))
tF=trimesh.load(d+'assembled-bracket-front.stl'); tR=trimesh.load(d+'assembled-bracket-rear.stl'); tC=trimesh.load(d+'assembled-front-cap.stl'); tA=trimesh.load(d+'assembled-cap-camera-arm.stl')
BF,BR,CAP,ARM,PSU=M_(tF),M_(tR),M_(tC),M_(tA),M_(trimesh.load(d+'ref-psu.stl')); I=M_(trimesh.load(d+'ref-idler.stl'))
ext=box(-30,-170,0,0,100,60); cage=box(-50,-216,0,0,-130,80); pulley=box(-54,-199,51,-35,-185,66)
belt=box(-45.7,-192,49.4,-36.7,116,52.8)+box(-45.7,-192,63.9,-36.7,116,65.3)
clamp=box(-61.5,-150,54.7,-30,93,84); plate=box(-57,-150,67,25.2,93,84)
bedfwd=box(-106.5,-290,92.8,77.5,143,300)        # the bed at its most forward with a print of any height on it
for n,m in(('front bracket',BF),('rear bracket',BR),('cap',CAP),('camera arm',ARM),('supply',PSU)):
    print('%-14s x extrusion %.3f x idler %.3f x Y motor cage %.3f x its pulley %.3f x belt %.3f x carriage clamp %.3f x carriage plate %.3f x bed forward %.3f'%(n,V(m,ext),V(m,I),V(m,cage),V(m,pulley),V(m,belt),V(m,clamp),V(m,plate),V(m,bedfwd)))
print('between parts: front bracket x supply %.3f, rear bracket x supply %.3f, cap x supply %.3f, cap x front bracket %.3f, arm x cap %.3f, arm x supply %.3f'%(V(BF,PSU),V(BR,PSU),V(CAP,PSU),V(CAP,BF),V(ARM,CAP),V(ARM,PSU)))
print('cap: X %.1f..%.1f, Y %.1f..%.1f, Z %.1f..%.1f; clear between it and the idler %.1f mm'%(*np.c_[tC.bounds[0],tC.bounds[1]].ravel(),-52.2-tC.bounds[1][0]))
lane=box(-67.2,-141,33.01,-52.2,128,300)
print('lane for the accelerometer, X -67.2..-52.2 above Z 33, supply\'s rear end to the cap\'s front: x front bracket %.3f x rear bracket %.3f x cap %.3f x arm %.3f x supply %.3f'%(V(lane,BF),V(lane,BR),V(lane,CAP),V(lane,ARM),V(lane,PSU)))
for k in(5,10,15,16,17,18): print('   bed at its most forward grown %2d mm all round x arm: %.2f'%(k,V(box(-106.5-k,-290,92.8-k,77.5+k,142.6+k,300),ARM)))
for dy in(1,10,40): print('  arm pulled %2d forward off the cap: x cap %.3f'%(dy,V(ARM.translate([0,dy,0]),CAP)))
xm=r['xm']; F=r['FACE']; S=r['ARM_SEAT']
for z in r['ARM_SCREW_Z']:
    sh=cyl_y(xm,z,F+S-16.0,F+S,1.5); hd=cyl_y(xm,z,F+S,F+S+3.0,2.75); key=cyl_y(xm,z,F+S+3.0,F+S+3.0+120.0,1.5)
    hole=cyl_y(xm,z,F-r['ARM_HOLE'],F,1.4); wall=cyl_y(xm,z,F-r['ARM_HOLE'],F,4.4)
    print('  arm screw at Z %.0f (M3 x 16): shank x arm %.3f, %.1f mm of it in the cap; head x arm %.3f; a hex key 120 long in front of it x arm %.3f x cap %.3f x idler %.3f; the cap\'s hole lies in solid: 3 mm round it missing %.3f mm3'%(z,V(sh,ARM),16.0-S,V(hd,ARM),V(key,ARM),V(key,CAP),V(key,I),(wall-hole).volume()-V(wall-hole,CAP)))
yb=r['Y_FB']
for z in r['CAP_SCREW_Z']:
    x=r['XL']; sh=cyl_y(x,z,yb,yb+35.0,1.5); hd=cyl_y(x,z,yb-3.0,yb,2.75); key=cyl_y(x,z,yb-3.0-110.0,yb-3.0,1.5)
    print('  cap screw at Z %.2f (M3 x 35 through the bracket): shank x bracket %.3f, %.1f mm in the cap; head x bracket %.3f x supply %.3f; hex key behind it x supply %.3f x brackets %.3f'%(z,V(sh,BF),yb+35.0-80.0,V(hd,BF),V(hd,PSU),V(key,PSU),V(key,BF)+V(key,BR)))
bad=0
for nm,B,y0,ym in(('front',BF,r['Y_FB'],r['YFRONT']-r['M3_END']),('rear',BR,r['Y_RB'],r['YS0']+r['M3_END'])):
    for z in r['SLOT_Z']:
        y=y0+r['M6_U']; bad+=V(cyl_x(y,z,r['XG1']-6.0,r['XG1'],5.0),B)+V(cyl_x(y,z,-130,r['XG1']-6.0,2.6),B)+V(box(r['XG1']-6.0-28.0,y-2.6,z-2.6,r['XG1']-6.0,y+2.6,z+2.6),B)
    for z in r['M3_Z']:
        lk=cyl_x(ym,z,r['XG0']+3.0,r['XG0']+21.0,2.2); bad+=V(cyl_x(ym,z,r['XG0'],r['XG0']+3.0,2.75),B)+V(lk,B)+V(lk,belt)+V(lk,I)
print('  brackets: four M6 (head, straight key, L-key) and four M3 (head, L-key): total overlap %.3f'%bad)
hy,hz=r['HINGE']
adp=trimesh.load(REPO+'/parts/c920-webcam-adapter/c920-gopro-adapter.stl'); adp.apply_translation([0,0,-23.1])
def placed(mesh,ang):
    q=mesh.copy(); q.apply_transform(trimesh.transformations.rotation_matrix(np.pi+np.radians(ang),[1,0,0])); q.apply_translation([xm,hy,hz]); return q
cam=trimesh.util.concatenate([trimesh.creation.box(bounds=[[-20,-15,-33.1],[20,15,-23.1]]),trimesh.creation.box(bounds=[[-47,-12,-62.1],[47,12,-33.1]])])
print('camera: pivot X %.1f (%.0f from the bed\'s centre line), Y %.0f (%.0f in front of the face), Z %.0f (bed surface 98.2); a C920 spans X %.1f..%.1f'%(xm,-15-xm,hy,hy-128,hz,xm-47,xm+47))
for ang in(-60,-45,-30,-15,0,15,30,45):
    a=M_(placed(adp,ang)); c=M_(placed(cam,ang))
    print('    C920 on the adapter at %+3d deg (+ = leaning toward the bed): adapter x arm %.3f, camera x arm %.3f x cap %.3f x bed forward %.3f x idler %.3f'%(ang,V(a,ARM),V(c,ARM),V(c,CAP),V(c,bedfwd),V(c,I)))
for nm in('bracket-front','bracket-rear','front-cap','cap-camera-arm'):
    p=trimesh.load(d+'kevin-psu-%s.stl'%nm); n=p.face_normals; a=p.area_faces; c=p.triangles_center
    onbed=c[:,2]<0.02
    row=['%2d deg: %.0f'%(t,a[(n[:,2]<-np.cos(np.radians(t))-1e-4)&~onbed].sum()) for t in(30,40,45,50)]
    print('AS PRINTED %-15s %s mm, on the bed %.0f mm2; faces off the bed that are flatter than '%(nm,np.round(p.extents,1),a[(n[:,2]<-0.99)&onbed].sum())+', '.join(row)+' mm2')
    down=(n[:,2]<-np.cos(np.radians(50))-1e-4)&~onbed; keys={}
    for i in np.nonzero(down)[0]:
        k=(tuple(np.round(n[i],1)),round(float(n[i]@c[i])/2,0)); keys.setdefault(k,[]).append(i)
    rows=sorted(((a[np.array(ii)].sum(),k[0],p.triangles[np.array(ii)].reshape(-1,3)) for k,ii in keys.items()),key=lambda q:-q[0])
    for ar,nn,vv in rows[:6]: print('     %5.1f mm2, %2.0f deg from flat, x %.1f..%.1f y %.1f..%.1f z %.1f..%.1f'%(ar,np.degrees(np.arccos(min(1.0,-nn[2]/np.linalg.norm(nn)))),vv[:,0].min(),vv[:,0].max(),vv[:,1].min(),vv[:,1].max(),vv[:,2].min(),vv[:,2].max()))
