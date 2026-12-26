"""The camera arm on the Y idler's front bolts (parts/camera-arm): clashes, screws, camera tilt, overhangs.
Booleans only, one thread.
usage: camera_arm.py camera-arm-build front-case-build screen-mount-build bezel-frame.stl ratrig-y_idler.stl
The three build folders are what each part's build.py wrote. bezel-frame.stl is the screen's printed front frame
(waveshare-4.3-dsi-v-minion-bezel-frame-colour1.stl), which is not in this repository. ratrig-y_idler.stl is in parts/psu-mount."""
import os; REPO=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import sys, pickle, numpy as np, trimesh, warnings
warnings.filterwarnings('ignore')
from manifold3d import Manifold, Mesh
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import travel as tv     # the bed and what moves with it: one model for every check
def M_(t): return Manifold(Mesh(vert_properties=np.asarray(t.vertices,np.float32),tri_verts=np.asarray(t.faces,np.uint32)))
def box(x0,y0,z0,x1,y1,z1): return Manifold.cube([x1-x0,y1-y0,z1-z0]).translate([x0,y0,z0])
def cyl_y(x,z,y0,y1,r): return Manifold.cylinder(y1-y0,r,r,48).rotate([-90,0,0]).translate([x,y0,z])
def cyl_x(y,z,x0,x1,r): return Manifold.cylinder(x1-x0,r,r,48).rotate([0,90,0]).translate([x0,y,z])
V=lambda a,c:(a^c).volume()
ad,cd,sd,bezf=sys.argv[1]+'/',sys.argv[2]+'/',sys.argv[3]+'/',sys.argv[4]
_i=trimesh.load(sys.argv[5]); _v=_i.vertices; IDLER=trimesh.Trimesh(np.c_[-_v[:,0]-23.6,128.0-_v[:,2],35.75-_v[:,1]],_i.faces,process=True)   # Rat Rig's idler into the case frame
At=trimesh.load(ad+'assembled-arm.stl'); A=M_(At); ref=pickle.load(open(ad+'ref.pkl','rb'))
I=M_(IDLER); FB=M_(trimesh.load(cd+'assembled-bottom.stl')); FT=M_(trimesh.load(cd+'assembled-top.stl')); PL=M_(trimesh.load(sd+'assembled-plate.stl'))
sref=pickle.load(open(sd+'ref.pkl','rb')); Mx=np.vstack([sref['M'],[0,0,0,1]])
b=trimesh.load(bezf); v=b.vertices; b=trimesh.Trimesh(np.c_[v[:,0],v[:,2]-14.34,-v[:,1]+0.7],b.faces,process=False); b.apply_transform(Mx); BZ=M_(b)
hy,hz=ref['HINGE']; xm=ref['xm']; X0,X1=ref['X']; FY=ref['FACE_Y']; bx=ref['BOLT_X']
print('ARM: bodies %d, %.1f cm3 (about %.0f g in PETG), X %.1f..%.1f, Y %.1f..%.1f, Z %.1f..%.1f; pivot Y %.0f (%.0f in front of the idler), Z %.0f (bed surface 98.2)'%(len(At.split(only_watertight=False)),At.volume/1000,At.volume/1000*1.27,*np.c_[At.bounds[0],At.bounds[1]].ravel(),hy,hy-FY,hz))
print('overlaps mm3: arm x idler %.3f x front case bottom %.3f x lid %.3f x screen plate %.3f x front frame %.3f'%(V(A,I),V(A,FB),V(A,FT),V(A,PL),V(A,BZ)))
print('  nearest the front case: arm X to %.1f, case wall from 6.0, front frame from 11.5, picture from 24.4; a C920 on the hinge reaches X %.1f'%(At.bounds[1][0],xm+47))
bed=tv.union(tv.swept(groups=('bed','print')))      # the bed through its whole travel and anything printed on it
under=tv.union(tv.swept(groups=('carriage','belt')))  # the carriage, its screws and the belt mount through the whole travel
g=tv.nearest(A,tv.swept(groups=('bed','carriage','belt'))); gp=tv.nearest(A,tv.swept(groups=('print',)))
print('  bed through its whole travel with a print of any height (plate front edge to Y %.1f; until 2026-12-26 this check had 143): x arm %.3f | carriage and belt mount: x arm %.3f'%(tv.BED[4]+tv.FWD,V(A,bed),V(A,under)))
print('  nearest moving part to the arm: %s, %.2f mm; nearest a print can come: %.2f mm'%(g[1],g[0],gp[0]))
for z in ref['BOLT_Z']:
    sh=cyl_y(bx,z,83.0,FY+ref['SEAT'],4.0); hd=cyl_y(bx,z,FY+ref['SEAT'],FY+ref['SEAT']+8.0,6.5); way=cyl_y(bx,z,FY+ref['SEAT']+8.0,215.0,6.6)
    print('  M8 x 50 at Z %.0f: shank x arm %.3f, head x arm %.3f, its way in from the front (13.2 round) x arm %.3f; plastic under the head %.1f; tip at Y %.0f (the M8 x 30 it replaces: 83)'%(z,V(sh,A),V(hd,A),V(way,A),ref['SEAT'],FY+ref['SEAT']-50))
adp=trimesh.load(REPO+'/parts/c920-webcam-adapter/c920-gopro-adapter.stl'); adp.apply_translation([0,0,-23.1])
def placed(mesh,ang):
    q=mesh.copy(); q.apply_transform(trimesh.transformations.rotation_matrix(np.pi+np.radians(ang),[1,0,0])); q.apply_translation([xm,hy,hz]); return q
cam=trimesh.util.concatenate([trimesh.creation.box(bounds=[[-20,-15,-33.1],[20,15,-23.1]]),trimesh.creation.box(bounds=[[-47,-12,-62.1],[47,12,-33.1]])])   # clip base and body, below the adapter's seat before it is turned over
res=[]
for ang in(-60,-45,-30,-15,0,15,20,25,30,45,60):
    a=M_(placed(adp,ang)); c=M_(placed(cam,ang)); res.append((ang,V(a,A),V(c,A),V(c,bed),V(c,FB)+V(c,FT)+V(c,BZ)))
print('  C920 on the adapter, tilted about the pivot (0 = upright, + = leaning toward the bed): overlap of adapter with arm / camera with arm / camera with bed space / camera with the case')
for r in res: print('    %+3d deg: %.3f / %.3f / %.3f / %.3f'%r)
piv=cyl_x(hy,hz,X0-ref['OFF']-1,X1-ref['OFF']+1,2.5); print('  M5 pivot bolt x arm %.3f'%V(piv,A))
p=trimesh.load(ad+'kevin-camera-arm.stl'); n=p.face_normals; a=p.area_faces; c=p.triangles_center
down=n[:,2]<-np.cos(np.radians(45))-1e-4; onbed=c[:,2]<0.02
print('AS PRINTED: %s mm, on the bed %.0f mm2, other faces flatter than 45 deg %.0f mm2'%(np.round(p.extents,1),a[down&onbed].sum(),a[down&~onbed].sum()))
keys={}
for i in np.nonzero(down&~onbed)[0]:
    k=(tuple(np.round(n[i],1)),round(float(n[i]@c[i]),0)); keys.setdefault(k,[]).append(i)
rows=sorted(((a[np.array(ii)].sum(),k[0],p.triangles[np.array(ii)].reshape(-1,3)) for k,ii in keys.items()),key=lambda r:-r[0])
for ar,nn,vv in rows[:6]: print('   %.0f mm2 normal %s at x %.1f..%.1f y %.1f..%.1f z %.1f..%.1f'%(ar,tuple(float(q) for q in nn),vv[:,0].min(),vv[:,0].max(),vv[:,1].min(),vv[:,1].max(),vv[:,2].min(),vv[:,2].max()))
