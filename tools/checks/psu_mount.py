"""Power supply brackets: clashes, screws and tool access, the nuts for the supply, overhangs. (Aldoale's covers on them: psu_front_cover.py, psu_back_cover.py.)
Booleans only, one thread, about a minute.
usage: psu_mount.py build-dir      (build-dir is what parts/psu-mount/build.py wrote)
The frame and belt are boxes with the numbers of docs/frame-geometry.md and parts/psu-mount/README.md. The bed, its carriage
and the belt mount are tools/checks/travel.py, swept through the whole Y travel."""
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
tF=trimesh.load(d+'assembled-bracket-front.stl'); tR=trimesh.load(d+'assembled-bracket-rear.stl')
BF,BR,PSU=M_(tF),M_(tR),M_(trimesh.load(d+'ref-psu.stl')); I=M_(trimesh.load(d+'ref-idler.stl'))
ext=box(-30,-170,0,0,100,60); cage=box(-50,-216,0,0,-130,80); pulley=box(-54,-199,51,-35,-185,66)
belt=box(-45.7,-192,49.4,-36.7,116,52.8)+box(-45.7,-192,63.9,-36.7,116,65.3)
clamp=tv.union(tv.swept(groups=('belt',))); plate=tv.union(tv.swept(groups=('carriage',)))   # through firmware Y -6 to 185
bedfwd=tv.union(tv.swept(groups=('bed','print')))   # the bed through its whole travel, with a print of any height on it
MOVING=tv.swept(groups=('bed','carriage','belt')); PRINTS=tv.swept(groups=('print',))
for n,m in(('front bracket',BF),('rear bracket',BR),('supply',PSU)):
    print('%-14s x extrusion %.3f x idler %.3f x Y motor cage %.3f x its pulley %.3f x belt %.3f x belt mount %.3f x carriage and its screws %.3f x bed and prints %.3f'%(n,V(m,ext),V(m,I),V(m,cage),V(m,pulley),V(m,belt),V(m,clamp),V(m,plate),V(m,bedfwd)))
print('between parts: front bracket x supply %.3f, rear bracket x supply %.3f; the front bracket ends at Y %.1f, the supply at %.1f'%(V(BF,PSU),V(BR,PSU),tF.bounds[1][1],r['YFRONT']))
lane=box(-67.2,-141,33.01,-52.2,128,300)
print('lane for the accelerometer, X -67.2..-52.2 above Z 33, supply\'s rear end to the idler\'s front: x front bracket %.3f x rear bracket %.3f x supply %.3f'%(V(lane,BF),V(lane,BR),V(lane,PSU)))
for n,m in(('front bracket',BF),('rear bracket',BR),('supply',PSU)):
    g=tv.nearest(m,MOVING); gp=tv.nearest(m,PRINTS)
    print('   %-14s nearest moving part over the whole Y travel: %s, %.2f mm; nearest a print can come: %.2f mm'%(n,g[1],g[0],gp[0]))
print('   (bed plate front edge at Y %.1f at firmware Y %.0f; until 2026-12-26 this check had it at 143)'%(tv.BED[4]+tv.FWD,tv.Y_MAX))
bad=0
for nm,B,y0,ym in(('front',BF,r['Y_FB'],r['YFRONT']-r['M3_END']),('rear',BR,r['Y_RB'],r['YS0']+r['M3_END'])):
    for z in r['SLOT_Z']:
        y=y0+r['M6_U']; bad+=V(cyl_x(y,z,r['XG1']-6.0,r['XG1'],5.0),B)+V(cyl_x(y,z,-130,r['XG1']-6.0,2.6),B)+V(box(r['XG1']-6.0-28.0,y-2.6,z-2.6,r['XG1']-6.0,y+2.6,z+2.6),B)
print('  brackets: four M6 (head, straight key from outside, L-key between the plates): total overlap %.3f'%bad)
# the supply's four M3: a screw from its cover side through its open slot, into a nut that slides into the plate from the plate's end
def nut(x,y,z,turn=0.0): return Manifold.cylinder(2.4,5.5/np.sqrt(3),5.5/np.sqrt(3),6).rotate([0,0,90+turn]).rotate([0,90,0]).translate([x,y,z])
xn=r['XP']+r['NUT_SKIN']+0.1; lane2=box(-67.2,-141,-20,-52.2,128,300)
for nm,B,ym,yend,sg in(('front',BF,r['YFRONT']-r['M3_END'],r['YFRONT'],1.0),('rear',BR,r['YS0']+r['M3_END'],r['YS0'],-1.0)):
    for z in r['M3_Z']:
        way=max(V(nut(xn,ym+sg*u,z),B) for u in np.arange(10.0,-0.01,-0.5))
        print('  %s bracket nut at Z %.1f: on its way in from the plate\'s end shares at most %.3f; seated %.3f; turned 30 degrees %.2f, pushed 1 mm toward the supply %.2f, 1 mm away from it %.2f (all three must be more than 0)%s'%(
            nm,z,way,V(nut(xn,ym,z),B),V(nut(xn,ym,z,30.0),B),V(nut(xn-1.0,ym,z),B),V(nut(xn+1.0,ym,z),B),''))
    z=r['M3_Z'][1]
    for Ls in(8,10,12,16):
        sc=cyl_x(ym,z,r['XP']-2.0,r['XP']-2.0+Ls,1.5)
        print('     M3 x %2d from the cover side (2 mm of supply base under its head): x bracket %.3f, tip %.1f mm past the nut, x the accelerometer\'s lane %.3f'%(Ls,V(sc,B),r['XP']-2.0+Ls-(xn+2.4),V(sc,lane2)))
# his two 2.8 mm holes in the outer end of each plate, for the long screws of his covers
for nm,B,ye,sg,dep in(('front',BF,r['YFRONT'],1.0,r['END_DEPTH']),('rear',BR,r['YS0'],-1.0,r['END_DEPTH'])):
    for z in r['END_Z']:
        x=r['XP']+r['T_OUT']/2; ya,yb=sorted((ye-sg*dep,ye)); hole=cyl_y(x,z,ya,yb,1.45); wall=cyl_y(x,z,ya,yb,2.4)      # the hole taken 0.05 larger: this cylinder has fewer sides than the part's
        print('  %s plate\'s end hole at Z %.1f: 2.8 mm, %.1f deep; 1.0 mm of plate round it missing %.3f mm3 (must be 0; the plate is 5.0 thick: 1.1 mm each side of the hole)'%(nm,z,dep,max(0.0,(wall-hole).volume()-V(wall-hole,B))))
for nm in('bracket-front','bracket-rear'):
    p=trimesh.load(d+'kevin-psu-%s.stl'%nm); n=p.face_normals; a=p.area_faces; c=p.triangles_center
    onbed=c[:,2]<0.02
    row=['%2d deg: %.0f'%(t,a[(n[:,2]<-np.cos(np.radians(t))-1e-4)&~onbed].sum()) for t in(30,40,45,50)]
    print('AS PRINTED %-15s %s mm, on the bed %.0f mm2; faces off the bed that are flatter than '%(nm,np.round(p.extents,1),a[(n[:,2]<-0.99)&onbed].sum())+', '.join(row)+' mm2')
    down=(n[:,2]<-np.cos(np.radians(50))-1e-4)&~onbed; keys={}
    for i in np.nonzero(down)[0]:
        k=(tuple(np.round(n[i],1)),round(float(n[i]@c[i])/2,0)); keys.setdefault(k,[]).append(i)
    rows=sorted(((a[np.array(ii)].sum(),k[0],p.triangles[np.array(ii)].reshape(-1,3)) for k,ii in keys.items()),key=lambda q:-q[0])
    for ar,nn,vv in rows[:6]: print('     %5.1f mm2, %2.0f deg from flat, x %.1f..%.1f y %.1f..%.1f z %.1f..%.1f'%(ar,np.degrees(np.arccos(min(1.0,-nn[2]/np.linalg.norm(nn)))),vv[:,0].min(),vv[:,0].max(),vv[:,1].min(),vv[:,1].max(),vv[:,2].min(),vv[:,2].max()))
