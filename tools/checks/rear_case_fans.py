"""The rear case's three 25 mm lid fans: clashes with the lid, bottom, board and drivers, lid removal, distances to the
heatsinks and plugs. usage: rear_case_fans.py rear-case-build      Needs the rtree package for the distance lines."""
import sys, numpy as np, trimesh, pickle, warnings
warnings.filterwarnings('ignore')
from manifold3d import Manifold, Mesh
from shapely.ops import unary_union
import trimesh.proximity as tp
def M(t): return Manifold(Mesh(vert_properties=np.asarray(t.vertices,np.float32),tri_verts=np.asarray(t.faces,np.uint32)))
d=sys.argv[1]+'/'; R=pickle.load(open(d+'ref.pkl','rb')); ref=R['ref']
B=trimesh.load(d+'build-frame-bottom.stl'); T=trimesh.load(d+'build-frame-top.stl'); mB,mT=M(B),M(T)
F=ref['fan25']; mF=M(F)
print('25 mm fans x lid %.3f, x bottom %.3f, x 40 mm fan %.3f; x '%((mT^mF).volume(),(mB^mF).volume(),(M(ref['fan'])^mF).volume())+', '.join('%s %.3f'%(k,(M(ref[k])^mF).volume()) for k in('pcb','drivers','sinks','plugs')))
lidset=mT+mF
for dz in (1,5,15,30):
    q=lidset.translate([0,0,dz]); print(f'  lid with its fans raised {dz:2d}: x bottom {(mB^q).volume():.3f}, x board parts {sum((M(ref[k])^q).volume() for k in("pcb","drivers","sinks","plugs")):.3f}')
fb=F.split(only_watertight=False)
for f in fb:
    v=f.vertices; low=v[v[:,2].argmin()]
    print('  fan at X %.1f: lowest corner Y %.1f Z %.1f | above the motor plugs by %.1f mm, above the heatsinks by %.1f mm, above the seam by %.1f mm'%(f.centroid[0],low[1],low[2],
          min(np.abs(tp.signed_distance(ref['plugs'],v)).min(),99),min(np.abs(tp.signed_distance(ref['sinks'],v)).min(),99),low[2]-29.16))
# sections across the boxes: a closed void where there is neither a slot nor the fan opening; solid in an end wall
def sect(x):
    s=T.section(plane_origin=[x,0,0],plane_normal=[1,0,0]); p,_=s.to_2D(); return unary_union(list(p.polygons_full))
def voids(poly): return [h for g in getattr(poly,'geoms',[poly]) for h in g.interiors]
from shapely.geometry import Polygon
for label,x in (('X/Y box, clear of slots and opening',116.0),('wall between the X/Y and middle boxes',84.2),('middle box, clear of slots and opening',56.2),('wall between the middle and Z/E boxes',54.2),('Z/E box, clear of slots and opening',23.0),('through a slot and a fan opening',99.2)):
    p=sect(x); vs=voids(p); print(f'  section at X {x:6.1f} ({label}): closed voids {len(vs)}'+(' area %s mm2'%[round(Polygon(v).area,1) for v in vs] if vs else ''))
# what the fan opening sees: rays from the fan's inlet toward the chamfer, across the opening
A=np.array([[1,0,0,0],[0,-0.70710678,-0.70710678,131.0],[0,0.70710678,-0.70710678,169.6-131.0]])
S0=(131.0+57.0-169.6)/0.70710678/2
for xc in R['FAN_X']:
    g=[(xc+dx,S0+ds) for dx in np.arange(-11,11.01,0.5) for ds in np.arange(-11,11.01,0.5) if np.hypot(dx,ds)<=11.0]
    o=np.array([A@np.array([x,s,0.3,1.0]) for x,s in g]); dirn=np.tile(A[:,:3]@np.array([0,0,-1.0]),(len(o),1))
    hit=T.ray.intersects_any(o,dirn); print('  fan at X %.1f: %d%% of its opening looks straight out through a slot (%.0f mm2 of %.0f)'%(xc,100*(~hit).mean(),(~hit).mean()*np.pi*11.0**2,np.pi*11.0**2))
m=T.copy(); m.apply_transform(trimesh.transformations.rotation_matrix(np.pi,[1,0,0])); m.apply_translation(-m.bounds[0]); n=m.face_normals; zc=m.triangles_center[:,2]
ang=np.degrees(np.arccos(np.clip(-n[:,2],-1,1))); down=(n[:,2]<-0.02)&(zc>0.1)
print('lid as printed: faces flatter than 45 deg: %.0f mm2; faces at 45 deg (the shelves and what the chamfer already has): %.0f mm2'%(m.area_faces[down&(ang<44)].sum(),m.area_faces[down&(ang>=44)&(ang<46.5)].sum()))
