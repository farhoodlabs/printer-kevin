"""Legacy interface test for the printed cage. For the installed joint see x_drive and x_camera_sightlines.
usage: x_motor_cage.py x-motor-cage-9mm-build [his-zx-base.stl]
The build folder is what the part's build.py wrote. The chain base is taken as its tongue alone, a box with the numbers read
from his machine model (88.2 to 144.0 out, 98.0 to 86.6 behind the cross piece's face, 4.7 thick on the deck, two 3.4 mm holes),
his two M3 x 16 as 3 mm rods from 231.7 to 247.7, and two M3 square nuts, 5.5 x 5.5 x 1.8. his-zx-base.stl is his ZX_BASE itself
in the case frame (exported from his STEP, not in this repository): with it the real part is tried as well, without it that
line says so. Booleans only. Exits non-zero if the base, a screw or a nut meets the cage, or a nut is not held."""
import os, sys, pickle, numpy as np, trimesh, warnings
warnings.filterwarnings('ignore')
from manifold3d import Manifold, Mesh
def M_(t): return Manifold(Mesh(vert_properties=np.asarray(t.vertices,np.float32),tri_verts=np.asarray(t.faces,np.uint32)))
def box(x0,y0,z0,x1,y1,z1): return Manifold.cube([x1-x0,y1-y0,z1-z0]).translate([x0,y0,z0])
def cyl_z(x,y,z0,z1,r): return Manifold.cylinder(z1-z0,r,r,48).translate([x,y,z0])
V=lambda a,b:(a^b).volume()
d=sys.argv[1]+'/'; r=pickle.load(open(d+'ref.pkl','rb')); ct=trimesh.load(d+'assembled-x-motor-cage.stl'); bad=0
# Return the test specimen to its original datum for this interface only.
ct.apply_translation([-r.get('CAGE_SHIFT', 0.), 0., 0.])
C=M_(ct)
print('Original cage attachment only. The installed ZX_BASE sits on the OV5640 carrier.')
sy,rear,deck=r['SCREW_Y'],r['REAR_Y'],r['DECK_Z']
print('cage: %.1f cm3, X %.1f..%.1f, Y %.1f..%.1f, Z %.1f..%.1f; rear face Y %.2f, deck Z %.1f'%(ct.volume/1000,*np.c_[ct.bounds[0],ct.bounds[1]].ravel(),rear,deck))
tongue=box(88.2,-98.0,deck,144.0,-86.6,deck+4.7)
for x in r['SCREW_X']: tongue=tongue-cyl_z(x,sy,deck-1,deck+6,1.7)
v0=V(tongue,C); v1=V(tongue.translate([0,0,-0.3]),C); bad+=v0>0.01
print('chain base (its tongue, as a box): x cage %.3f mm3; pressed 0.3 mm down it shares %.1f mm3, so it rests on %.0f mm2 of deck'%(v0,v1,v1/0.3))
lip=V(tongue.translate([0,0,-0.3]),C^box(0,rear-1,deck-2,300,r['PAD_Y'][0],deck+1))
print('   of that, on the rear lip %.0f mm2 and on the two pads %.0f mm2'%(lip/0.3,(v1-lip)/0.3))
if len(sys.argv)>2:
    Z=M_(trimesh.load(sys.argv[2])); vz=V(Z,C); bad+=vz>0.5
    print('his chain base itself: x cage %.3f mm3; pressed 0.3 mm down %.1f mm3'%(vz,V(Z.translate([0,0,-0.3]),C)))
else: print('his chain base itself: SKIPPED, its file was not given')
for x in r['SCREW_X']:
    sh=cyl_z(x,sy,231.7,247.7,1.5); vs=V(sh,C); bad+=vs>0.01
    zn=r['NUT_Z'][1]-1.8-0.15
    def nut(dy=0.0,dx=0.0,dz=0.0,turn=0.0): return Manifold.cube([5.5,5.5,1.8]).translate([-2.75,-2.75,0]).rotate([0,0,turn]).translate([x+dx,sy+dy,zn+dz])
    way=max(V(nut(dy=-float(u)),C) for u in np.arange(0.0,20.01,0.5)); seat=V(nut(),C); turned=V(nut(turn=45.0),C); up=V(nut(dz=1.0),C); side=min(V(nut(dx=1.0),C),V(nut(dx=-1.0),C)); deeper=V(nut(dy=1.5),C)
    ok=way<0.01 and seat<0.01 and turned>0.5 and up>1.0 and side>0.5 and deeper>0.5 and vs<0.01; bad+=not ok
    print('screw at %.2f out: M3 x 16 shank x cage %.3f; its end is %.1f above the hole\'s bottom; nut on its way in from the rear %.3f, seated %.3f; turned 45 degrees %.2f, lifted 1 mm %.2f, moved 1 mm sideways %.2f, pushed 1.5 mm further in %.2f (all four must be more than 0)  %s'%(x,vs,231.7-r['HOLE_Z0'],way,seat,turned,up,side,deeper,'ok' if ok else 'FAILS'))
    # plastic left round the slot: a shell of thickness t round it must lie in the cage, except behind the rear face
    w=r['NUT_W']/2; z0,z1=r['NUT_Z']; y1=r['NUT_Y1']
    tp=0
    for t in (1.0,1.5,2.0,3.0):
        shell=(box(x-w-t,rear,z0-t,x+w+t,y1+t,z1+t)-box(x-w,rear-1,z0,x+w,y1,z1))-cyl_z(x,sy,r['HOLE_Z0'],deck+2,r['HOLE_D']/2)
        miss=shell-C
        if miss.volume()>0.05:
            v=np.asarray(miss.to_mesh().vert_properties)[:,:3]; print('   plastic round its nut slot: whole to %.1f mm; at %.1f mm it is missing %.2f mm3, at X %.1f..%.1f Y %.1f..%.1f Z %.1f..%.1f'%(tp,t,miss.volume(),*np.c_[v.min(0),v.max(0)].ravel())); break
        tp=t
    else:
        tp=3.0
        print('   plastic round its nut slot: whole to 3 mm on every side')
    bad+=tp<1.5
p=trimesh.load(d+'kevin-x-motor-cage-9mm-no-stop.stl'); n=p.face_normals; a=p.area_faces; c=p.triangles_center
down=n[:,2]<-np.cos(np.radians(45))-1e-4; onbed=c[:,2]<0.02
print('as printed: %s mm, on the bed %.0f mm2, other faces flatter than 45 degrees %.0f mm2'%(np.round(p.extents,1).tolist(),a[down&onbed].sum(),a[down&~onbed].sum()))
print('%d faults'%bad); sys.exit(1 if bad else 0)
