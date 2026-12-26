"""The front case with the screen set into its front, and the screen's plate: clashes, lid and screen removal, nut seats
and ways in, the Pi's way out, plugs on the GPIO header, overhangs. Booleans only, one thread.
usage: front_case_and_screen.py front-case-build screen-mount-build bezel-frame.stl frame.pkl
The build folders are what each part's build.py wrote. bezel-frame.stl is the screen's printed front frame, not in this
repository. frame.pkl comes from frame_parts.py."""
import sys, pickle, numpy as np, trimesh, warnings
warnings.filterwarnings('ignore')
from manifold3d import Manifold, Mesh
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import travel as tv     # the bed and what moves with it: one model for every check
def M_(t): return Manifold(Mesh(vert_properties=np.asarray(t.vertices,np.float32),tri_verts=np.asarray(t.faces,np.uint32)))
def box(x0,y0,z0,x1,y1,z1): return Manifold.cube([x1-x0,y1-y0,z1-z0]).translate([x0,y0,z0])
V=lambda a,c:(a^c).volume()
fd,sd,bez,frm=sys.argv[1]+'/',sys.argv[2]+'/',sys.argv[3],sys.argv[4]
Bt=trimesh.load(fd+'assembled-bottom.stl'); Tt=trimesh.load(fd+'assembled-top.stl'); FB=M_(Bt); FT=M_(Tt); fref=pickle.load(open(fd+'ref.pkl','rb'))
ref=pickle.load(open(sd+'ref.pkl','rb')); Mm=fref['MC']; Mx=np.vstack([Mm,[0,0,0,1]]); assert np.allclose(Mm,ref['M']),'case and plate scripts disagree on where the screen is'
Pt=trimesh.load(sd+'assembled-plate.stl'); PL=M_(Pt)
b=trimesh.load(bez); v=b.vertices; b=trimesh.Trimesh(np.c_[v[:,0],v[:,2]-14.34,-v[:,1]+0.7],b.faces,process=False); b.apply_transform(Mx); BZ=M_(b); bzv=b.vertices
P=fref['parts']; pi=[M_(p) for p in P.values()]; R=M_(trimesh.load(fd+'ref-relay.stl')); F=M_(trimesh.load(fd+'ref-fan.stl')); lcd=[M_(p) for p in ref['lcd'].values()]
LC=lcd[0]
for q in lcd[1:]: LC=LC+q
PIa=pi[0]
for q in pi[1:]: PIa=PIa+q
SW=PL+BZ+LC
th=np.radians(fref['TILT']); ca,sa=np.cos(th),np.sin(th); nrm=np.array([0,ca,sa])
f=lambda m: m.transform(Mm)
print('BOTTOM: bodies %d, %.1f cm3, X %.1f..%.1f, Y %.1f..%.1f, Z %.1f..%.1f | LID: bodies %d, Y to %.1f | PLATE: bodies %d, Z %.1f..%.1f'%(len(Bt.split(only_watertight=False)),Bt.volume/1000,*np.c_[Bt.bounds[0],Bt.bounds[1]].ravel(),len(Tt.split(only_watertight=False)),Tt.bounds[1][1],len(Pt.split(only_watertight=False)),Pt.bounds[0][2],Pt.bounds[1][2]))
print('overlaps mm3: BOTTOM x lid %.3f x plate %.3f x front frame %.3f x LCD %.3f | lid x plate %.3f x front frame %.3f x LCD %.3f | plate x LCD %.3f | Pi x plate %.3f x front frame %.3f x LCD %.3f'%(V(FB,FT),V(FB,PL),V(FB,BZ),V(FB,LC),V(FT,PL),V(FT,BZ),V(FT,LC),V(PL,LC),V(PIa,PL),V(PIa,BZ),V(PIa,LC)))
for dz in(1,10,40): print('  lid raised %2d: x BOTTOM %.3f x plate %.3f x front frame %.3f'%(dz,V(FT.translate([0,0,dz]),FB),V(FT.translate([0,0,dz]),PL),V(FT.translate([0,0,dz]),BZ)))
for d in(1,10,30): print('  screen (plate, LCD, front frame) pulled %2d out square to its face: x BOTTOM %.3f x lid %.3f'%(d,V(SW.translate(list(nrm*d)),FB),V(SW.translate(list(nrm*d)),FT)))
pv=Pt.vertices; allv=np.r_[bzv,pv]
print('  screen: top Z %.1f (lid 60, idler top 66.5), front-most Y %.1f, BOTTOM front-most Y %.2f (old front wall 104, idler face 128), front frame lower edge Z %.1f, plate lowest Z %.1f; front frame X %.1f..%.1f'%(allv[:,2].max(),allv[:,1].max(),Bt.bounds[1][1],bzv[:,2].min(),pv[:,2].min(),bzv[:,0].min(),bzv[:,0].max()))
mv=tv.swept(groups=('bed','carriage','belt'))
print('  the bed, its carriage and their screws through the whole Y travel (tools/checks/travel.py), nearest part and gap: '+'; '.join('%s: %s, %.2f mm'%((k,)+tv.nearest(m,mv)[1::-1]) for k,m in(('plate',PL),('LCD',LC),('front frame',BZ),('lid',FT),('BOTTOM',FB))))
head=Manifold.cylinder(6.0,5.0,5.0,48).rotate([0,90,0]).translate([5.0,90.0,45.0])
print('  head of the idler\'s upper M6 bolt (X 5..11, Y 90, Z 45): x plate %.3f x front frame %.3f x LCD %.3f x BOTTOM %.3f'%(V(head,PL),V(head,BZ),V(head,LC),V(head,FB)))
frame=pickle.load(open(frm,'rb'))
for n,h in frame:
    if len(h.faces)<4 or abs(h.volume)<1e-6: continue
    o=(V(M_(h),FB),V(M_(h),PL)+V(M_(h),BZ),V(M_(h),FT))
    if max(o)>1e-3: print('  frame part',n.split('/')[-1],'x BOTTOM %.2f, x plate or front frame %.2f, x lid %.2f'%o)
nr=5.5/np.sqrt(3)
for x,z in fref['SC_BEZEL']:
    up=z>0; sg=1.0 if x>0 else -1.0; ny=(fref['SC_NUT_UP'] if up else fref['SC_NUT_LO'])[0]; ln=30.0 if up else 25.0
    nut=f(Manifold.cylinder(2.4,nr,nr,6).rotate([0,0,90 if up else 0]).rotate([-90,0,0]).translate([x,ny+0.05,z]))
    if up: way=f(box(x-2.75,ny+0.05,z+3.4,x+2.75,ny+2.45,z+13))
    else:  way=f(box(min(x-sg*3.4,x-sg*12.5),ny+0.05,z-2.75,max(x-sg*3.4,x-sg*12.5),ny+2.45,z+2.75))
    sh=f(Manifold.cylinder(ln-1.0,1.5,1.5,24).rotate([-90,0,0]).translate([x,-13.2,z]))
    print('  frame screw (%+.1f,%+.1f) %s: nut x BOTTOM %.3f; way in x BOTTOM %.3f x lid %.3f x Pi %.3f; shank x BOTTOM %.3f x plate %.3f x lid %.3f'%(x,z,'upper, M3 x 30, nut from the top' if up else 'lower, M3 x 25, nut from the side',V(nut,FB),V(way,FB),V(way,FT),V(way,PIa),V(sh,FB),V(sh,PL),V(sh,FT)))
rib={'along the LCD back, connector to X 81':f(box(-52.0,0.3,-8.5,-8.0,5.0,8.5)),'along the LCD back, X 81 to 38, within 2 mm':f(box(-8.0,0.3,-8.5,35.0,2.0,8.5)),
     'back over the board, X 38..54':box(38.0,62.0,28.0,54.0,98.0,33.0),'toward the Pi connector':box(17.0,58.5,28.0,54.0,74.5,33.0),'down into it':box(16.5,58.5,24.6,20.5,74.5,33.0)}
for n,r in rib.items(): print('  ribbon space, %-44s x BOTTOM %.3f x lid %.3f x plate %.3f x Pi %.3f'%(n+':',V(r,FB),V(r,FT),V(r,PL),V(r,PIa)))
plugs=box(22.7,88.5,27.4,35.4,93.5,42.0)+box(58.3,88.5,27.4,65.9,93.5,42.0); rall=Manifold()
for r in rib.values(): rall=rall+r
print('  jumper plugs on GPIO pins 1-10 and 29-34 (taken to Z 42): x plate %.3f x LCD %.3f x BOTTOM %.3f x lid %.3f x the ribbon spaces %.3f'%(V(plugs,PL),V(plugs,LC),V(plugs,FB),V(plugs,FT),V(plugs,rall)))
ins=Manifold.cylinder(5.0,2.0,2.0,32).rotate([0,90,0]).translate([131.5,83.0,48.5])
x,z=-56.5,24.0; nyu=fref['SC_NUT_UP']; big=f(Manifold.cylinder(nyu[1]-nyu[0]+1.6,5.8/np.sqrt(3)+0.8,5.8/np.sqrt(3)+0.8,6).rotate([0,0,90]).rotate([-90,0,0]).translate([x,nyu[0]-0.8,z]))
print('  nut pocket by the baffle, grown 0.8 all round: x the baffle seat\'s upper front insert hole %.3f'%V(big,ins))
acc=Manifold()
for x in(-49.65,49.65): acc=acc+f(Manifold.cylinder(14.0,2.6,2.6,32).rotate([-90,0,0]).translate([x,6.3,30.9]))
print('  way to the LCD\'s two upper standoff screws through the wedge (5.2 mm round): x plate %.3f'%V(acc,PL))
print('CASE: Pi parts worst x BOTTOM %.3f x lid %.3f x relay %.3f | relay x BOTTOM %.3f | fan x BOTTOM %.3f x lid %.3f'%(max(V(p,FB) for p in pi),max(V(p,FT) for p in pi),max(V(p,R) for p in pi),V(R,FB),V(F,FB),V(F,FT)))
print('  Pi out with the screen off: raised 2 %.3f, 12 %.3f; then slid toward the baffle at 12 up: 3 %.3f, 6 %.3f, 9 %.3f; then raised at 9 over: 20 %.3f, 30 %.3f, 45 %.3f (x BOTTOM) | straight up 30: %.3f'%tuple([V(PIa.translate(t),FB) for t in([0,0,2],[0,0,12],[3,0,12],[6,0,12],[9,0,12],[9,0,20],[9,0,30],[9,0,45],[0,0,30])]))
print('  Pi raised 12 with the screen on: x plate %.3f x LCD %.3f'%(V(PIa.translate([0,0,12]),PL),V(PIa.translate([0,0,12]),LC)))
x0,x1,y0,y1=fref['POWER']
w=Manifold()
for sx in(-1,1):
    for sy in(-1,1): w=w+Manifold.cylinder(21.0,2.25,2.25,32).translate([(x0+x1)/2+sx*2.25,(y0+y1)/2+sy*2.25,-16.0])
run=box(27.5,80.0,8.0,36.5,y1-4.0,14.0)
tx,ty=fref['POWER_TIE']; tie=box(tx-2.0,ty-4.3,4.0,tx+2.0,ty+4.3,7.8)
print('  power: four 4.5 mm wires up through the floor at X %.0f..%.0f Y %.0f..%.0f: x BOTTOM %.3f x plate %.3f x LCD %.3f x Pi %.3f | then back under the Pi: x BOTTOM %.3f x Pi %.3f x plate %.3f | tie-down x Pi %.3f'%(x0,x1,y0,y1,V(w,FB),V(w,PL),V(w,LC),V(w,PIa),V(run,FB)-V(tie,FB)*0,V(run,PIa),V(run,PL),V(tie,PIa)))
for name,fn in(('BOTTOM','kevin-front-case-bottom.stl'),('LID','kevin-front-case-top.stl')):
    p=trimesh.load(fd+fn); n=p.face_normals; a=p.area_faces; c=p.triangles_center
    down=n[:,2]<-np.cos(np.radians(45))-1e-4; onbed=c[:,2]<0.02
    print('%s as printed: %s mm, on the bed %.0f mm2, other faces flatter than 45 deg %.0f mm2'%(name,np.round(p.extents,1),a[down&onbed].sum(),a[down&~onbed].sum()))
p=trimesh.load(sd+'kevin-screen-plate.stl'); n=p.face_normals; a=p.area_faces; c=p.triangles_center
down=n[:,2]<-np.cos(np.radians(45))-1e-4; onbed=c[:,2]<0.02
print('PLATE as printed: %s mm, on the bed %.0f mm2, other faces flatter than 45 deg %.0f mm2'%(np.round(p.extents,1),a[down&onbed].sum(),a[down&~onbed].sum()))
