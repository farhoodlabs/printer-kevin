"""Historical check for 37947a3 (2026-12-26). Use the matching assembly and builds.

Aldoale's front cover (Printables 298752, not in this repository) on the new front bracket: does it go on, what does it
cover, where do the DC leads leave, what comes near it.
usage: psu_front_cover.py psu-mount-build "Front cover whit logo RatRig.stl"      (or his "Front Cover.stl")
His frame to the case frame on this mount: X = -60.5 - y, Y = 55 + z (his front support's rear end is this front
bracket's), Z = 35.55 - x. His file puts the front cover 100 mm in front of where it belongs (the back cover and side
door 43.8 mm behind: psu_back_cover.py).
Exits non-zero if a line that must be 0 is not."""
import sys, os, pickle, numpy as np, trimesh, warnings
warnings.filterwarnings('ignore')
from manifold3d import Manifold, Mesh
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import travel as tv     # the bed and what moves with it
SHIFT=-100.0
def M_(t): return Manifold(Mesh(vert_properties=np.asarray(t.vertices,np.float32),tri_verts=np.asarray(t.faces,np.uint32)))
def box(x0,y0,z0,x1,y1,z1): return Manifold.cube([x1-x0,y1-y0,z1-z0]).translate([x0,y0,z0])
def cyl_y(x,z,y0,y1,rad): return Manifold.cylinder(y1-y0,rad,rad,48).rotate([-90,0,0]).translate([x,y0,z])
V=lambda a,c:(a^c).volume()
bad=0
def must0(what,v):
    global bad
    print('  %-78s %.3f mm3%s'%(what,v,'' if v<1e-3 else '   <-- NOT 0')); bad+=v>=1e-3
d=sys.argv[1]+'/'; r=pickle.load(open(d+'ref.pkl','rb'))
m=trimesh.load(sys.argv[2]); v=m.vertices
fc=trimesh.Trimesh(np.c_[-60.5-v[:,1],r['Y_FB']+v[:,2]+SHIFT,35.55-v[:,0]],m.faces,process=True); FC=M_(fc); b=fc.bounds
BF=M_(trimesh.load(d+'assembled-bracket-front.stl')); PSU=M_(trimesh.load(d+'ref-psu.stl')); I=M_(trimesh.load(d+'ref-idler.stl'))
ext=box(-30,-170,0,0,100,60); belt=box(-45.7,-192,49.4,-36.7,116,52.8)+box(-45.7,-192,63.9,-36.7,116,65.3)
YF=r['YFRONT']; XP=r['XP']
print('1. His front cover on the new mount: X %.2f..%.2f, Y %.1f..%.1f, Z %.1f..%.1f (closed %s, %.1f cm3)'%(b[0][0],b[1][0],b[0][1],b[1][1],b[0][2],b[1][2],fc.is_watertight,fc.volume/1000))
must0('x front bracket',V(FC,BF)); must0('x supply',V(FC,PSU)); must0('x Y idler',V(FC,I)); must0('x bed extrusion',V(FC,ext)); must0('x Y belt',V(FC,belt))
for k in(0.2,0.5,1.0): print('   supply grown %.1f mm x cover: %.2f mm3; the bracket\'s plate grown the same x cover: %.2f'%(k,V(FC,box(XP-r['PT']-k,0,r['ZP'][0]-k,XP+k,YF+k,r['ZP'][1]+k)),V(FC,box(XP-k,r['Y_FB'],r['ZP'][0]-k,XP+r['T_OUT']+k,YF+k,r['ZP'][1]+k))))
print('   it reaches %.1f mm beyond the supply\'s outer face, %.1f above its top, %.1f below its underside, %.1f in front of its end; it covers the supply\'s last %.1f mm'%((XP-r['PT'])-b[0][0],b[1][2]-r['ZP'][1],r['ZP'][0]-b[0][2],b[1][1]-YF,YF-b[0][1]))
print('2. Held by two long screws into the end of the bracket\'s plate')
for z in r['END_Z']:
    x=XP+r['T_OUT']/2; sc=cyl_y(x,z,YF-r['END_DEPTH']+0.5,YF+9.0,1.5); hole=cyl_y(x,z,YF-r['END_DEPTH'],YF+0.01,1.45); wall=cyl_y(x,z,YF-r['END_DEPTH'],YF,1.4+1.0)
    print('   a 3 mm screw on the line of the plate\'s end hole at Z %.1f: x cover %.2f mm3 (near 0: the cover has a hole on that line); the plate\'s hole is %.1f deep, with 1.0 mm of plate round it missing %.3f mm3'%(z,V(sc,FC),r['END_DEPTH'],max(0.0,(wall-hole).volume()-V(wall-hole,BF))))
xn=XP+r['NUT_SKIN']+0.1
for z in r['M3_Z']:
    n=Manifold.cylinder(2.4,5.5/np.sqrt(3),5.5/np.sqrt(3),6).rotate([0,0,90]).rotate([0,90,0]).translate([xn,YF-r['M3_END']+2.0,z])
    print('   front bracket nut at Z %.1f, 2 mm back out of its seat: x cover %.2f mm3 (more than 0: the cover shuts it in)'%(z,V(n,FC)))
print('3. What it covers, and the leads\' way out')
Y0,Y1=YF+0.5,b[1][1]-2.5
n=fc.face_normals; a=fc.area_faces; c=fc.triangles_center; sel=n[:,1]<-0.999                    # its faces that look back: the largest is the front wall's inside
vals,inv=np.unique(np.round(c[sel,1],2),return_inverse=True); inner=float(vals[np.argmax(np.bincount(inv,weights=a[sel]))])
print('   in front of the supply\'s end, inside, to its front wall: %.1f mm for the leads'%(inner-YF))
for nm,w in(('outer side',box(b[0][0],Y0,b[0][2],b[0][0]+1.5,Y1,b[1][2])),('top',box(b[0][0],Y0,b[1][2]-1.5,b[1][0],Y1,b[1][2])),('bottom',box(b[0][0],Y0,b[0][2],b[1][0],Y1,b[0][2]+1.5)),('front',box(b[0][0],b[1][1]-1.7,b[0][2],b[1][0],b[1][1]-0.2,b[1][2])),('bracket\'s side',box(b[1][0]-1.5,Y0,b[0][2],b[1][0],Y1,b[1][2]))):
    miss=w-FC; big=[q.bounding_box() for q in sorted(miss.decompose(),key=lambda t:-t.volume()) if q.volume()>60.0]
    print('   lead space, %-15s %5.1f %% of a 1.5 mm skin there is cover%s'%(nm+':',100*(1-miss.volume()/w.volume()),''.join('; open Y %.1f..%.1f Z %.1f..%.1f'%(q[1],q[4],q[2],q[5]) for q in big)))
# four 4.5 mm leads, two by two: 9 x 9. His opening is a round-ended slot about 9.7 mm tall where it is narrowest; a 10 x 10 box clips it by 0.3 mm3
L1=box(-100.0,YF+4.8,5.2,-60.0,YF+13.8,14.2); L2=box(-70.0,YF+4.8,-12.0,-61.0,YF+13.8,14.2); L3=box(-70.0,YF+4.8,-14.0,32.0,YF+13.8,-5.0)
print('   his opening for the leads: a 10 x 10 mm box through it x cover %.3f mm3 (it is about 9.7 mm tall at its narrowest)'%V(box(-100.0,YF+4.3,4.7,-60.0,YF+14.3,14.7),FC))
for nm,Lb in(('a 9 x 9 bundle out through the opening in its side, towards the idler',L1),('down in the lane between the cover and the idler',L2),('along under the idler and the extrusion to X 32',L3)):
    print('   leads: %-72s x cover %.3f x front bracket %.3f x supply %.3f x idler %.3f x extrusion %.3f'%(nm,V(Lb,FC),V(Lb,BF),V(Lb,PSU),V(Lb,I),V(Lb,ext))); bad+=(V(Lb,FC)+V(Lb,BF)+V(Lb,PSU)+V(Lb,I)+V(Lb,ext))>=1e-3
print('4. Beside the idler and under the bed')
lane=box(-67.2,-141,33.01,-52.2,128,300); must0('x the lane for the accelerometer (X -67.2..-52.2 above Z 33)',V(lane,FC))
print('   between the cover and the idler: %.1f mm (the owner asked for 15); its front face is %.1f mm behind the idler\'s; its top is %.1f mm above the idler\'s'%(-52.2-b[1][0],128.0-b[1][1],b[1][2]-66.5))
MOVING=tv.swept(groups=('bed','carriage','belt')); PRINTS=tv.swept(groups=('print',))
must0('x the bed, its carriage and the belt mount through the whole Y travel',V(FC,tv.union(MOVING)))
must0('x a print of any height on the bed, through the whole Y travel',V(FC,tv.union(PRINTS)))
g=tv.nearest(FC,MOVING); gp=tv.nearest(FC,PRINTS)
print('   nearest moving part over the whole Y travel: %s, %.2f mm; nearest a print can come: %.2f mm'%(g[1],g[0],gp[0]))
print('\n%d line(s) that must be 0 are not'%bad if bad else '\n0 faults')
sys.exit(1 if bad else 0)
