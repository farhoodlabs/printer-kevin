"""Minimal STEP (AP214) reader: assembly tree + per-occurrence vertex clouds (from VERTEX_POINTs), no CAD kernel.
usage: stepbox.py file.step out.pkl"""
import re, sys, pickle, numpy as np, collections
txt=open(sys.argv[1],'r',errors='replace').read()
i0=txt.index('DATA;'); body=txt[i0+5:]
ents={}; 
for m in re.finditer(r'#(\d+)\s*=\s*(.*?);[ \t]*\r?\n',body,re.S):
    ents[int(m.group(1))]=m.group(2)
print('entities',len(ents),file=sys.stderr)
num=r'[-+0-9.eE]+'
pts={}; dirs={}; ax={}; vtx={}
breps=[]; absr={}; sr_items={}; srr=[]; sdr={}; pds={}; pd={}; pdf={}; prod={}; nauo={}; cdsr=[]; rrwt={}; idt={}
ref=re.compile(r'#(\d+)')
for k,v in ents.items():
    t=v.lstrip('( \n\r\t')
    if t.startswith('CARTESIAN_POINT'):
        m=re.search(r"\(\s*("+num+r")\s*,\s*("+num+r")\s*,\s*("+num+r")\s*\)",v)
        if m: pts[k]=(float(m.group(1)),float(m.group(2)),float(m.group(3)))
    elif t.startswith('DIRECTION'):
        m=re.search(r"\(\s*("+num+r")\s*,\s*("+num+r")\s*,\s*("+num+r")\s*\)",v)
        if m: dirs[k]=(float(m.group(1)),float(m.group(2)),float(m.group(3)))
    elif t.startswith('AXIS2_PLACEMENT_3D'):
        a=re.search(r"AXIS2_PLACEMENT_3D\s*\(\s*'[^']*'\s*,\s*(#\d+|\$)\s*,\s*(#\d+|\$)\s*,\s*(#\d+|\$)",v); ax[k]=[None if g=='$' else int(g[1:]) for g in a.groups()]
    elif t.startswith('VERTEX_POINT'): vtx[k]=int(ref.search(v).group(1))
    elif t.startswith('MANIFOLD_SOLID_BREP') or t.startswith('BREP_WITH_VOIDS'): breps.append(k)
    elif t.startswith('ADVANCED_BREP_SHAPE_REPRESENTATION'): absr[k]=[int(x) for x in ref.findall(v)]
    elif t.startswith('SHAPE_REPRESENTATION_RELATIONSHIP') and 'REPRESENTATION_RELATIONSHIP_WITH' not in v:
        r=[int(x) for x in ref.findall(v)]; srr.append((r[0],r[1]))
    elif t.startswith('SHAPE_REPRESENTATION'): sr_items[k]=[int(x) for x in ref.findall(v)]
    elif t.startswith('SHAPE_DEFINITION_REPRESENTATION'):
        r=[int(x) for x in ref.findall(v)]; sdr[r[0]]=r[1]
    elif t.startswith('PRODUCT_DEFINITION_SHAPE'): pds[k]=int(ref.findall(v)[-1])
    elif t.startswith('PRODUCT_DEFINITION_FORMATION'): pdf[k]=int(ref.findall(v)[0])
    elif t.startswith('PRODUCT_DEFINITION_CONTEXT') or t.startswith('PRODUCT_DEFINITION_WITH'): pass
    elif t.startswith('PRODUCT_DEFINITION'): pd[k]=int(ref.findall(v)[0])
    elif t.startswith('PRODUCT_CONTEXT') or t.startswith('PRODUCT_RELATED') or t.startswith('PRODUCT_CATEGORY'): pass
    elif t.startswith('PRODUCT'):
        m=re.search(r"PRODUCT\s*\(\s*'((?:[^']|'')*)'",v); prod[k]=m.group(1) if m else '?'
    elif t.startswith('NEXT_ASSEMBLY_USAGE_OCCURRENCE'):
        r=[int(x) for x in ref.findall(v)]; nm=re.findall(r"'((?:[^']|'')*)'",v); nauo[k]=(r[0],r[1],nm[1] if len(nm)>1 else '')
    elif t.startswith('CONTEXT_DEPENDENT_SHAPE_REPRESENTATION'):
        r=[int(x) for x in ref.findall(v)]; cdsr.append((r[0],r[1]))
    elif 'REPRESENTATION_RELATIONSHIP_WITH_TRANSFORMATION' in v:
        m=re.search(r"REPRESENTATION_RELATIONSHIP\s*\([^#]*#(\d+)\s*,\s*#(\d+)",v)
        tr=re.search(r"REPRESENTATION_RELATIONSHIP_WITH_TRANSFORMATION\s*\(\s*#(\d+)",v)
        rrwt[k]=(int(m.group(1)),int(m.group(2)),int(tr.group(1)))
    elif t.startswith('ITEM_DEFINED_TRANSFORMATION'):
        r=[int(x) for x in ref.findall(v)]; idt[k]=(r[0],r[1])
def M(a):
    p,z,x=ax[a]; o=np.array(pts[p]); Z=np.array(dirs[z]) if z else np.array([0,0,1.]); X=np.array(dirs[x]) if x else np.array([1.,0,0])
    Z=Z/np.linalg.norm(Z); X=X-Z*(X@Z); X=X/np.linalg.norm(X); Y=np.cross(Z,X)
    T=np.eye(4); T[:3,0]=X; T[:3,1]=Y; T[:3,2]=Z; T[:3,3]=o; return T
# vertex cloud per brep
def cloud(b):
    seen=set(); stack=[b]; out=[]
    while stack:
        k=stack.pop()
        if k in seen: continue
        seen.add(k)
        if k in vtx: out.append(pts[vtx[k]]); continue
        v=ents.get(k)
        if v is None or k in pts or k in dirs: continue
        stack.extend(int(x) for x in ref.findall(v))
    return np.array(out) if out else np.zeros((0,3))
brep_set=set(breps)
# pd -> shape rep -> breps
pd_name={k:prod[pdf[v]] for k,v in pd.items() if v in pdf and pdf[v] in prod}
pds_of_pd={}; pds_of_nauo={}
for k,v in pds.items():
    if v in pd: pds_of_pd[v]=k
    elif v in nauo: pds_of_nauo[v]=k
sr_of_pd={p:sdr[s] for p,s in pds_of_pd.items() if s in sdr}
pd_of_sr={v:k for k,v in sr_of_pd.items()}
link=collections.defaultdict(list)
for a,b in srr: link[a].append(b); link[b].append(a)
def breps_of_sr(s):
    out=[]
    for r in [s]+link.get(s,[]):
        for it in absr.get(r,[])+sr_items.get(r,[]):
            if it in brep_set: out.append(it)
    return out
# child transforms
children=collections.defaultdict(list)
for rr,pdsid in cdsr:
    n=pds.get(pdsid)
    if n not in nauo or rr not in rrwt: continue
    parent,child,nm=nauo[n]; r1,r2,t=rrwt[rr]; a,b=idt[t]
    Ma,Mb=M(a),M(b)
    if sr_of_pd.get(child)==r1: T=Mb@np.linalg.inv(Ma)
    else: T=Ma@np.linalg.inv(Mb)
    children[parent].append((child,nm,T))
allch={c for v in children.values() for c,_,_ in v}
roots=[p for p in pd if p not in allch]
print('roots',[pd_name.get(r) for r in roots],file=sys.stderr)
cache={}
occ=[]
def walk(p,T,path,depth=0):
    s=sr_of_pd.get(p); name=pd_name.get(p,'?')
    bs=breps_of_sr(s) if s else []
    if bs:
        for b in bs:
            if b not in cache: cache[b]=cloud(b)
            c=cache[b]
            if len(c): occ.append((path+'/'+name, (c@T[:3,:3].T+T[:3,3]).astype(np.float32)))
    for child,nm,Tc in children.get(p,[]): walk(child,T@Tc,path+'/'+name,depth+1)
for r in roots: walk(r,np.eye(4),'')
print('occurrences with geometry',len(occ),file=sys.stderr)
pickle.dump(occ,open(sys.argv[2],'wb'))
