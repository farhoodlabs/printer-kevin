"""Are the two non-zero lines of front_case_and_screen.py artefacts of the frame model, or clashes?
usage: frame_artefacts.py front-case-build frame.pkl occ.pkl his-case.model
(1) The cross piece against the case: prints the box of what they share. A film 0.024 mm thick over the face they touch is
    the frame's position, rounded to 0.1 mm when it was put into the case frame.
(2) The cast corner against the lid: the check uses the corner's convex hull. This places Squirrelbrain's own lid on his own
    machine model and takes the same overlap in his corner. If his lid shares the same volume with that hull, the number
    is the hull, not the lid.
his-case.model is 3D/3dmodel.model unzipped from his "V-Minion_Case_1.0.3mf" (Printables 303376), not in this repository."""
import sys, re, pickle, itertools, numpy as np, trimesh, warnings
def mat(s):
    v=[float(x) for x in s.split()]; M=np.eye(4); M[:3,:3]=np.array(v[:9]).reshape(4,3)[:3].T if False else np.array(v[:9]).reshape(3,3).T; M[:3,3]=v[9:12]; return M
def load3mf(path):
    t=open(path).read()
    objs={}
    for m in re.finditer(r'<object\s+([^>]*)>(.*?)</object>',t,re.S):
        attrs=dict(re.findall(r'(\w[\w:]*)="([^"]*)"',m.group(1))); body=m.group(2)
        oid=attrs['id']; name=attrs.get('name','')
        if '<mesh>' in body:
            V=np.array(re.findall(r'<vertex x="([-\d.eE+]+)" y="([-\d.eE+]+)" z="([-\d.eE+]+)"',body),float)
            F=np.array(re.findall(r'<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"',body),int)
            objs[oid]=('mesh',name,trimesh.Trimesh(V,F,process=False))
        else:
            comps=[(c[0],mat(c[1]) if c[1] else np.eye(4)) for c in re.findall(r'<component objectid="(\d+)"(?:[^>]*?transform="([^"]*)")?',body)]
            objs[oid]=('comp',name,comps)
    def build(oid,M):
        k,name,v=objs[oid]
        if k=='mesh': m=v.copy(); m.apply_transform(M); return [(name,m)]
        out=[]
        for cid,cm in v:
            for n2,m in build(cid,M@cm): out.append((name+'/'+n2 if name else n2,m))
        return out
    parts=[]
    for it in re.findall(r'<item objectid="(\d+)"(?:[^>]*?transform="([^"]*)")?',t):
        parts+=build(it[0],mat(it[1]) if it[1] else np.eye(4))
    return parts
warnings.filterwarnings('ignore')
from manifold3d import Manifold, Mesh
from scipy.spatial import cKDTree
def M_(t): return Manifold(Mesh(vert_properties=np.asarray(t.vertices,np.float32),tri_verts=np.asarray(t.faces,np.uint32)))
fd=sys.argv[1]+'/'; frame=pickle.load(open(sys.argv[2],'rb')); occ=pickle.load(open(sys.argv[3],'rb'))
B=M_(trimesh.load(fd+'assembled-bottom.stl')); T=M_(trimesh.load(fd+'assembled-top.stl'))
for n,h in frame:
    if '3060 115' in n or 'cast_corner' in n:
        for lab,m in(('bottom',B),('lid',T)):
            x=m^M_(h); v=x.volume()
            if v>0.01:
                bb=x.bounding_box(); t=trimesh.Trimesh(np.asarray(x.to_mesh().vert_properties)[:,:3],np.asarray(x.to_mesh().tri_verts))
                print('%-28s x %-6s %8.2f mm3, box X %.3f..%.3f Y %.3f..%.3f Z %.3f..%.3f; hull of the part: %s'%(n[-28:],lab,v,bb[0],bb[3],bb[1],bb[4],bb[2],bb[5],np.round(h.bounds,3).tolist()))
if len(sys.argv)>4:
    his=[m for n,m in load3mf(sys.argv[4]) if n=='TOP'][0]; his=trimesh.Trimesh(his.vertices,his.faces,process=True); pts=None
    for name,c in occ:
        if name.split('/')[-1]=='TOP_2': pts=np.c_[-0.5-c[:,0],-41.2-c[:,1],c[:,2]]
    best=None; e=pts.max(0)-pts.min(0)
    for perm in itertools.permutations(range(3)):
        for sg in itertools.product((1,-1),repeat=3):
            R=np.zeros((3,3))
            for i,(p,s) in enumerate(zip(perm,sg)): R[i,p]=s
            if np.linalg.det(R)<0: continue
            v=his.vertices@R.T
            if np.abs((v.max(0)-v.min(0))-e).max()>1.5: continue
            v=v+(pts.min(0)-v.min(0)); sc=float(np.mean(cKDTree(v).query(pts)[0]))
            if best is None or sc<best[0]: best=(sc,v)
    print('his own lid placed on his model: mean distance of the model\'s points to it %.3f mm'%best[0])
    HL=M_(trimesh.Trimesh(best[1],his.faces,process=True))
    for name,c in occ:
        if name.split('/')[-1]=='cast_corner':
            C=np.c_[-0.5-c[:,0],-41.2-c[:,1],c[:,2]]; h=trimesh.convex.convex_hull(C); v=(HL^M_(h)).volume()
            print('   his lid x the hull of the cast corner at X %.0f..%.0f Y %.0f..%.0f Z %.0f..%.0f: %.2f mm3'%(*np.c_[h.bounds[0],h.bounds[1]].ravel(),v))
