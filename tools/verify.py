"""Rebuild every part from its script and compare the result with the committed print files.
usage: verify.py out-dir      (run from anywhere; needs numpy, trimesh, manifold3d, shapely)
Prints, for each committed STL, whether the fresh build is byte for byte the same."""
import sys, os, subprocess, hashlib, glob, numpy as np, trimesh, time
repo=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); out=os.path.abspath(sys.argv[1]); py=sys.executable
ALIAS={'skr2-fan-clip.stl':'fan-clip-print.stl','skr2-fan-duct.stl':'fan-duct-print.stl'}   # the fan clip's scripts write other names
SOURCE={'ratrig-y_idler.stl','x_motor_cage-9mm-dan-cernogorsky.stl'}                                                              # an input, not an output
JOBS=[('front-case','build.py',['{o}']),('rear-case','build.py',['{o}']),('screen-mount','build.py',['{o}']),('riser-camera-mount','build.py',['{o}']),
      ('psu-mount','build.py',['{o}','{p}/ratrig-y_idler.stl']),('x-motor-cage-9mm','build.py',['{o}','{p}/x_motor_cage-9mm-dan-cernogorsky.stl']),('c920-webcam-adapter','build.py',['{o}/c920-gopro-adapter.stl']),
      ('skr2-driver-fan-clip','clip.py',['{o}']),('skr2-driver-fan-clip','duct.py',['{o}'])]
def sig(f):
    m=trimesh.load(f); v=np.round(m.vertices[np.lexsort(m.vertices.T)],3); return len(m.faces),round(float(abs(m.volume)),1),np.round(m.extents,2).tolist(),hashlib.sha1(v.tobytes()).hexdigest()[:10]
for part,script,args in JOBS:
    p=f'{repo}/parts/{part}'; o=f'{out}/{part}-{script[:-3]}'; os.makedirs(o,exist_ok=True); t=time.time()
    r=subprocess.run([py,'-B',f'{p}/{script}']+[a.format(o=o,p=p) for a in args],capture_output=True,text=True,cwd=o)
    print(f'== {part}/{script}: exit {r.returncode}, {time.time()-t:.0f} s'+('' if r.returncode==0 else '\n   '+r.stderr.strip().splitlines()[-1][:200]))
    for f in sorted(glob.glob(f'{p}/*.stl')):
        n=os.path.basename(f); g=f'{o}/{ALIAS.get(n,n)}'
        if n in SOURCE: continue
        if not os.path.exists(g):
            if part!='skr2-driver-fan-clip': print(f'   {n:42s} NOT PRODUCED by this script')
            continue
        same=open(f,'rb').read()==open(g,'rb').read(); a,b=sig(f),sig(g)
        print(f'   {n:42s} {"identical bytes" if same else ("same mesh" if a==b else "DIFFERENT")}  faces {a[0]} vol {a[1]} mm3 size {a[2]}')
