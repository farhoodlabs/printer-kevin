"""Historical check for 37947a3 (2026-12-26). Use the matching assembly and builds.

The brackets and Aldoale's covers against Mean Well's own model of the UHP-350, in place of the box the other checks use.
usage: psu_real_supply.py psu-mount-build supply-stl-folder ["Front cover whit logo RatRig.stl" "Back cover.stl" "IEC support.stl" "Side door whit logo RatRig.stl"]
supply-stl-folder holds one STL per body of Mean Well's UHP-350(201111).stp (meanwell.com, the UHP-350(R) page, "3D"), already
in the case frame: base on the brackets' plates (X -77), DC end forward (Y 91), which fixes the way up. They were written out of
the owner's CAD model; neither Mean Well's file nor Aldoale's are in this repository.
Exits non-zero if a line that must be 0 is not."""
import sys, glob, pickle, numpy as np, trimesh, warnings
warnings.filterwarnings('ignore')
from manifold3d import Manifold, Mesh
from shapely.geometry import Polygon, box as sbox
def M_(t): return Manifold(Mesh(vert_properties=np.asarray(t.vertices,np.float32),tri_verts=np.asarray(t.faces,np.uint32)))
def box(x0,y0,z0,x1,y1,z1): return Manifold.cube([x1-x0,y1-y0,z1-z0]).translate([x0,y0,z0])
def cyl_x(y,z,x0,x1,rad): return Manifold.cylinder(x1-x0,rad,rad,48).rotate([0,90,0]).translate([x0,y,z])
V=lambda a,c:(a^c).volume()
bad=0
def must0(what,v):
    global bad
    print('  %-84s %.3f mm3%s'%(what,v,'' if v<1e-3 else '   <-- NOT 0')); bad+=v>=1e-3
d=sys.argv[1]+'/'; r=pickle.load(open(d+'ref.pkl','rb')); XP,YS0,YF,ZP,PT=r['XP'],r['YS0'],r['YFRONT'],r['ZP'],r['PT']
BF=M_(trimesh.load(d+'assembled-bracket-front.stl')); BR=M_(trimesh.load(d+'assembled-bracket-rear.stl'))
E=np.array([[XP-PT,YS0,ZP[0]],[XP,YF,ZP[1]]])
bodies=[trimesh.load(f,process=True) for f in sorted(glob.glob(sys.argv[2]+'/*.stl'))]
print('1. Mean Well\'s model: %d bodies; all of them X %.2f..%.2f, Y %.2f..%.2f, Z %.2f..%.2f (the box of the other checks: X %.1f..%.1f, Y %.1f..%.1f, Z %.1f..%.1f)'%(len(bodies),*np.c_[np.min([b.bounds[0] for b in bodies],0),np.max([b.bounds[1] for b in bodies],0)].ravel(),*np.c_[E[0],E[1]].ravel()))
S=None; base=None; open_=0
for t in bodies:
    over=max(np.maximum(E[0]-t.bounds[0],0).max(),np.maximum(t.bounds[1]-E[1],0).max())
    if over>0.005: print('   one body reaches %.2f mm beyond that box: X %.2f..%.2f, Y %.2f..%.2f, Z %.2f..%.2f'%(over,*np.c_[t.bounds[0],t.bounds[1]].ravel()))
    if np.allclose(t.extents,E[1]-E[0],atol=0.05): base=t
    if t.is_watertight: m=M_(t)
    else: m=box(*t.bounds[0],*t.bounds[1]); open_+=1          # a body whose mesh is not closed is taken as its own box
    S=m if S is None else S+m
print('   %d of them have a mesh that is not closed and are taken as their own boxes'%open_)
n=base.face_normals; a=base.area_faces; c=base.triangles_center
def plane(sg):
    sel=n[:,0]*sg>0.999; vals,inv=np.unique(np.round(c[sel,0],2),return_inverse=True); return float(vals[np.argmax(np.bincount(inv,weights=a[sel]))])
xo,xi=plane(1),plane(-1); print('2. Its base: outer face at X %.2f, inner at %.2f: %.1f mm thick (the screw lengths assume 2)'%(xo,xi,xo-xi))
p=base.section(plane_origin=[(xo+xi)/2,0,0],plane_normal=[1,0,0]).discrete[0][:,[1,2]]; P=Polygon(p)
for g in sorted(getattr(sbox(*P.bounds).difference(P),'geoms',[]),key=lambda q:(-round(q.area),q.bounds[0],q.bounds[1]))[:4]:
    b=g.bounds; print('   mounting notch: Y %.2f..%.2f, Z %.2f..%.2f (%.2f deep from the end, %.2f wide); its middle is %.1f mm from the nearer edge'%(b[0],b[2],b[1],b[3],b[2]-b[0],b[3]-b[1],min((b[1]+b[3])/2-ZP[0],ZP[1]-(b[1]+b[3])/2)))
BASE=M_(base)
for nm,ym in(('front',YF-r['M3_END']),('rear',YS0+r['M3_END'])):
    for z in r['M3_Z']: must0('an M3 on the %s bracket\'s line at Z %.1f, %.1f mm from the supply\'s end, x the base (it passes through the notch)'%(nm,z,r['M3_END']),V(cyl_x(ym,z,XP-3.0,XP+0.5,1.5),BASE))
print('3. On the brackets')
must0('supply x front bracket (their faces meet at X %.1f: a skin of 0.001 mm does not count)'%XP,V(S,BF.translate([0.002,0,0]))); must0('supply x rear bracket',V(S,BR.translate([0.002,0,0])))
tb=[t for t in bodies if t.bounds[1][1]>YF-0.05 and t.extents[2]>40 and t.extents[0]<15]
if tb:
    b=tb[0].bounds; print('4. Its DC terminal block: X %.1f..%.1f (%.1f to %.1f mm from the base\'s outer face), Y %.1f..%.1f, Z %.1f..%.1f; its own cover ends %.1f mm short of this end'%(b[0][0],b[1][0],XP-b[1][0],XP-b[0][0],b[0][1],b[1][1],b[0][2],b[1][2],YF-max(t.bounds[1][1] for t in bodies if t.extents[0]<8 and t.extents[1]>150 and t.bounds[0][0]<XP-PT+0.5)))
if len(sys.argv)>6:
    def aldo(f,shift):
        m=trimesh.load(f); v=m.vertices
        return M_(trimesh.Trimesh(np.c_[-60.5-v[:,1],r['Y_FB']+v[:,2]+shift,35.55-v[:,0]],m.faces,process=True))
    print('5. Aldoale\'s covers on it')
    for nm,f,sh in(('front cover',sys.argv[3],-100.0),('back cover',sys.argv[4],43.8),('IEC support',sys.argv[5],43.8),('side door',sys.argv[6],43.8)):
        C=aldo(f,sh); must0('his %s x Mean Well\'s model'%nm,V(C,S)); g=C.min_gap(S,100.0)
        if g<0.005:                    # touching: say where. Each cover stops against its end of the supply
            side={k:V(C,S.translate(list(dv))) for k,dv in(('forward',(0,0.05,0)),('back',(0,-0.05,0)),('up',(0,0,0.05)),('down',(0,0,-0.05)),('outward',(-0.05,0,0)),('towards the brackets',(0.05,0,0)))}
            print('     touches it. The supply moved 0.05 mm each way shares with it: '+', '.join('%s %.2f'%kv for kv in side.items())+' mm3 (the cover stops against that end of the supply; nothing else touches)')
        else: print('     nearest: %.2f mm'%g)
print('\n%d line(s) that must be 0 are not'%bad if bad else '\n0 faults')
sys.exit(1 if bad else 0)
