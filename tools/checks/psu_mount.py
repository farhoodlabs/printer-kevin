"""Power supply brackets, front cap and the camera arm on the cap: clashes, screws and tool access, camera tilt, overhangs.
Booleans only, one thread, about a minute.
usage: psu_mount.py build-dir      (build-dir is what parts/psu-mount/build.py wrote)
The frame and belt are boxes with the numbers of docs/frame-geometry.md and parts/psu-mount/README.md. The bed, its carriage
and the belt mount are tools/checks/travel.py, swept through the whole Y travel."""
import os; REPO=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import sys, pickle, numpy as np, trimesh, warnings
warnings.filterwarnings('ignore')
from manifold3d import Manifold, Mesh
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import travel as tv     # the bed and what moves with it: one model for every check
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
clamp=tv.union(tv.swept(groups=('belt',))); plate=tv.union(tv.swept(groups=('carriage',)))   # through firmware Y -6 to 185
bedfwd=tv.union(tv.swept(groups=('bed','print')))   # the bed through its whole travel, with a print of any height on it
MOVING=tv.swept(groups=('bed','carriage','belt')); PRINTS=tv.swept(groups=('print',))
for n,m in(('front bracket',BF),('rear bracket',BR),('cap',CAP),('camera arm',ARM),('supply',PSU)):
    print('%-14s x extrusion %.3f x idler %.3f x Y motor cage %.3f x its pulley %.3f x belt %.3f x belt mount %.3f x carriage and its screws %.3f x bed and prints %.3f'%(n,V(m,ext),V(m,I),V(m,cage),V(m,pulley),V(m,belt),V(m,clamp),V(m,plate),V(m,bedfwd)))
print('between parts: front bracket x supply %.3f, rear bracket x supply %.3f, cap x supply %.3f, cap x front bracket %.3f, arm x cap %.3f, arm x supply %.3f'%(V(BF,PSU),V(BR,PSU),V(CAP,PSU),V(CAP,BF),V(ARM,CAP),V(ARM,PSU)))
print('cap: X %.1f..%.1f, Y %.1f..%.1f, Z %.1f..%.1f; clear between it and the idler %.1f mm'%(*np.c_[tC.bounds[0],tC.bounds[1]].ravel(),-52.2-tC.bounds[1][0]))
lane=box(-67.2,-141,33.01,-52.2,128,300)
print('lane for the accelerometer, X -67.2..-52.2 above Z 33, supply\'s rear end to the cap\'s front: x front bracket %.3f x rear bracket %.3f x cap %.3f x arm %.3f x supply %.3f'%(V(lane,BF),V(lane,BR),V(lane,CAP),V(lane,ARM),V(lane,PSU)))
for n,m in(('front bracket',BF),('rear bracket',BR),('cap',CAP),('camera arm',ARM),('supply',PSU)):
    g=tv.nearest(m,MOVING); gp=tv.nearest(m,PRINTS)
    print('   %-14s nearest moving part over the whole Y travel: %s, %.2f mm; nearest a print can come: %.2f mm'%(n,g[1],g[0],gp[0]))
print('   (bed plate front edge at Y %.1f at firmware Y %.0f; until 2026-12-26 this check had it at 143)'%(tv.BED[4]+tv.FWD,tv.Y_MAX))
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
print('  brackets: four M6 (head, straight key from outside, L-key between the plates): total overlap %.3f'%bad)
# the supply's four M3: a screw from its cover side through its open slot, into a nut that slides into the plate from the plate's end
def nut(x,y,z,turn=0.0): return Manifold.cylinder(2.4,5.5/np.sqrt(3),5.5/np.sqrt(3),6).rotate([0,0,90+turn]).rotate([0,90,0]).translate([x,y,z])
xn=r['XP']+r['NUT_SKIN']+0.1; lane2=box(-67.2,-141,-20,-52.2,128,300)
for nm,B,ym,yend,sg in(('front',BF,r['YFRONT']-r['M3_END'],r['Y_FB']+r['LEN'],1.0),('rear',BR,r['YS0']+r['M3_END'],r['YS0'],-1.0)):
    for z in r['M3_Z']:
        way=max(V(nut(xn,ym+sg*u,z),B) for u in np.arange(10.0,-0.01,-0.5))
        print('  %s bracket nut at Z %.1f: on its way in from the plate\'s end shares at most %.3f; seated %.3f; turned 30 degrees %.2f, pushed 1 mm toward the supply %.2f, 1 mm away from it %.2f (all three must be more than 0)%s'%(
            nm,z,way,V(nut(xn,ym,z),B),V(nut(xn,ym,z,30.0),B),V(nut(xn-1.0,ym,z),B),V(nut(xn+1.0,ym,z),B),'; with the cap on, the nut 2 mm back out of its seat x cap %.2f (more than 0: it cannot leave)'%V(nut(xn,ym+sg*2.0,z),CAP) if nm=='front' else ''))
    z=r['M3_Z'][1]
    for Ls in(8,10,12,16):
        sc=cyl_x(ym,z,r['XP']-2.0,r['XP']-2.0+Ls,1.5)
        print('     M3 x %2d from the cover side (2 mm of supply base under its head): x bracket %.3f, tip %.1f mm past the nut, x the accelerometer\'s lane %.3f'%(Ls,V(sc,B),r['XP']-2.0+Ls-(xn+2.4),V(sc,lane2)))
# the DC leads (issue #25): out of the supply's front end, down inside the cap's chamber, out under it and across to the front case's floor
cx0,cy0,cz0,cx1,cy1,cz1=r['CHAMBER']; tz=r['TERM_Z']
L1=box(-92.5,r['YFRONT'],tz[0]+1,-87.5,96.0,tz[1]-1); L2=box(-95.0,95.0,-12.0,-85.0,105.0,tz[1]-1); L3=box(-95.0,95.0,-14.0,32.0,105.0,-4.0)
print('DC leads: chamber in the cap X %.1f..%.1f, %.0f mm deep in front of the supply\'s end, up to Z %.0f, open below; terminals between Z %.0f and %.0f'%(cx0,cx1,r['LEAD_D'],cz1,tz[0],tz[1]))
for nm,Lb in(('5 mm wide, out of the end and forward 16',L1),('10 x 10 down through the chamber',L2),('10 x 10 along under the cap, the lane, the idler and the extrusion to X 32',L3)):
    print('   leads %-72s x cap %.3f x front bracket %.3f x supply %.3f x idler %.3f x extrusion %.3f'%(nm,V(Lb,CAP),V(Lb,BF),V(Lb,PSU),V(Lb,I),V(Lb,ext)))
print('   cap left round the chamber: outer side %.1f mm, bracket side %.1f mm, in front %.1f mm, above %.1f mm at the rear; the arm\'s two holes end %.1f mm in front of it'%(cx0-tC.bounds[0][0],tC.bounds[1][0]-cx1,r['FACE']-cy1,60.0-cz1,(r['FACE']-r['ARM_HOLE'])-cy1))
hy,hz=r['HINGE']
adp=trimesh.load(REPO+'/parts/c920-webcam-adapter/c920-gopro-adapter.stl'); adp.apply_translation([0,0,-23.1])
def placed(mesh,ang):
    q=mesh.copy(); q.apply_transform(trimesh.transformations.rotation_matrix(np.pi+np.radians(ang),[1,0,0])); q.apply_translation([xm,hy,hz]); return q
cam=trimesh.util.concatenate([trimesh.creation.box(bounds=[[-20,-15,-33.1],[20,15,-23.1]]),trimesh.creation.box(bounds=[[-47,-12,-62.1],[47,12,-33.1]])])
print('camera: pivot X %.1f (%.0f from the bed\'s centre line), Y %.0f (%.0f in front of the face), Z %.0f (bed surface 98.2); a C920 spans X %.1f..%.1f'%(xm,-15-xm,hy,hy-128,hz,xm-47,xm+47))
for ang in(-60,-45,-30,-15,0,15,20,25,30,45):
    a=M_(placed(adp,ang)); c=M_(placed(cam,ang))
    print('    C920 on the adapter at %+3d deg (+ = leaning toward the bed): adapter x arm %.3f, camera x arm %.3f x cap %.3f x bed and prints %.3f x idler %.3f'%(ang,V(a,ARM),V(c,ARM),V(c,CAP),V(c,bedfwd),V(c,I)))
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
