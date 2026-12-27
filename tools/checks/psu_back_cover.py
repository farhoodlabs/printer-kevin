"""Aldoale's back cover and side door (Printables 298752, not in this repository) on the new rear bracket: do they still go on?
usage: psu_back_cover.py psu-mount-build "Back cover.stl" "Side door whit logo RatRig.stl" ["IEC support.stl"]
His files are exported pulled apart along the supply. In his frame the two supports sit as assembled (front support z 0..36,
back support z -184..-159, the supply between z -184 and 36). The back cover and the side door belong 43.8 mm further
forward than their files put them: then the cover's inner ledge meets the end of the back support's plate. (The front
cover belongs 100 mm further back: psu_front_cover.py.) His frame to the case frame on this mount: X = -60.5 - y,
Y = 55 + z (his front support's rear end is this front bracket's), Z = 35.55 - x."""
import sys, pickle, numpy as np, trimesh, warnings
warnings.filterwarnings('ignore')
from manifold3d import Manifold, Mesh
SHIFT=43.8
d=sys.argv[1]+'/'; r=pickle.load(open(d+'ref.pkl','rb')); XP,YS0,ZP=r['XP'],r['YS0'],r['ZP']
def aldo(f,shift):
    m=trimesh.load(f); v=m.vertices
    return trimesh.Trimesh(np.c_[-60.5-v[:,1],r['Y_FB']+v[:,2]+shift,35.55-v[:,0]],m.faces,process=False)
def M_(t): return Manifold(Mesh(vert_properties=np.asarray(t.vertices,np.float32),tri_verts=np.asarray(t.faces,np.uint32)))
def box(x0,y0,z0,x1,y1,z1): return Manifold.cube([x1-x0,y1-y0,z1-z0]).translate([x0,y0,z0])
V=lambda a,c:(a^c).volume()
bc=aldo(sys.argv[2],SHIFT); sd=aldo(sys.argv[3],SHIFT)
print('his back cover on the new mount: X %.1f..%.1f, Y %.1f..%.1f, Z %.1f..%.1f'%tuple(np.c_[bc.bounds[0],bc.bounds[1]].ravel()))
print('his side door:                   X %.1f..%.1f, Y %.1f..%.1f, Z %.1f..%.1f'%tuple(np.c_[sd.bounds[0],sd.bounds[1]].ravel()))
BC,SD=M_(bc),M_(sd); BR=M_(trimesh.load(d+'assembled-bracket-rear.stl')); PSU=M_(trimesh.load(d+'ref-psu.stl'))
cage=box(-50,-216,0,0,-130,80); pulley=box(-54,-199,51,-35,-185,66); ext=box(-30,-170,0,0,100,60); motor=box(-32,-212,33,10,-170,79); shaft=box(-54,-193,57,8,-176,60)
print('back cover x rear bracket %.3f, x supply %.3f, x side door %.3f, x Y motor cage %.3f, x its pulley %.3f, x Y motor %.3f, x its shaft %.3f, x extrusion %.3f'%(V(BC,BR),V(BC,PSU),V(BC,SD),V(BC,cage),V(BC,pulley),V(BC,motor),V(BC,shaft),V(BC,ext)))
for k in(0.2,0.5,1.0): print('   supply grown %.1f mm x back cover: %.2f mm3; rear bracket\'s plate grown the same x back cover: %.2f'%(k,V(BC,box(XP-r['PT']-k,YS0-k,ZP[0]-k,XP+k,r['YFRONT'],ZP[1]+k)),V(BC,box(XP-k,YS0-k,ZP[0]-k,XP+r['T_OUT']+k,r['Y_RB']+r['LEN'],ZP[1]+k))))
for z in r["END_Z"]:
    sc=Manifold.cylinder(60,1.5,1.5,24).rotate([-90,0,0]).translate([XP+r['T_OUT']/2,YS0-60.0,z])
    print('   a 3 mm screw on the line of the plate\'s end hole at Z %.1f, from 60 mm behind the plate\'s end: x back cover %.2f mm3 (near 0: the cover has a hole on that line)'%(z,V(sc,BC)))
xn=r['XP']+r['NUT_SKIN']+0.1
for z in r['M3_Z']:
    n=Manifold.cylinder(2.4,5.5/np.sqrt(3),5.5/np.sqrt(3),6).rotate([0,0,90]).rotate([0,90,0]).translate([xn,r['YS0']+r['M3_END']-2.0,z])
    print('   rear bracket nut at Z %.1f, 2 mm back out of its seat: x back cover %.2f mm3 (more than 0: the cover shuts it in)'%(z,V(n,BC)))
print('rear end of the cover is at Y %.1f; the Y motor cage ends at -216.0, the rear case at -166, the bed extrusion at -170'%bc.bounds[0][1])
if len(sys.argv)>4:                    # the plate the mains inlet snaps into: in his file it lies against the cover's rear end
    ie=aldo(sys.argv[4],SHIFT); IE=M_(ie)
    print('his IEC support:                 X %.1f..%.1f, Y %.1f..%.1f, Z %.1f..%.1f'%tuple(np.c_[ie.bounds[0],ie.bounds[1]].ravel()))
    print('IEC support x back cover %.3f, x side door %.3f, x rear bracket %.3f, x supply %.3f, x Y motor cage %.3f, x its pulley %.3f, x Y motor %.3f, x its shaft %.3f; between it and the cover %.2f mm'%(V(IE,BC),V(IE,SD),V(IE,BR),V(IE,PSU),V(IE,cage),V(IE,pulley),V(IE,motor),V(IE,shaft),IE.min_gap(BC,5.0)))
    print('   from the supply\'s rear end (its mains terminals) to the plate: %.1f mm inside the cover for the inlet\'s body and its wires; the plate\'s rear face is at Y %.1f, %.1f mm short of the Y motor cage\'s rear end; the plug and cord stand out behind it'%(r['YS0']-ie.bounds[1][1],ie.bounds[0][1],ie.bounds[0][1]+216.0))
else: print('his IEC support: SKIPPED, its file was not given')
