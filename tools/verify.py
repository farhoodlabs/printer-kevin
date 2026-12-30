"""Rebuild and check the Pi, SKR 2, UHP mounts, samples, rear cooling geometry and 24 V entry.
All rebuilt STLs remain on print hold.
usage: verify.py out-dir (needs numpy, scipy, trimesh, manifold3d, shapely and solidcraft-cli)
Set KEVIN_ASSEMBLY to the full printer .sc to include installed Y-chain checks.
Exit nonzero on failed builds, missing or changed meshes, or a mounting check failure."""
import sys, os, subprocess, hashlib, glob, numpy as np, trimesh, time
from print_hold import HEADER, NOTICE, audit
from checks.lid_fans import front as check_front_lid
from checks.pi_mounts import check as check_pi_mounts
from checks.skr_mounts import check as check_skr_mounts
from checks.rear_case_fans import check as check_rear_fans
from checks.psu_nuts import check as check_psu_nuts
from checks.psu_back_cover import check as check_psu_inlet
from pathlib import Path
print(NOTICE)
problems = audit()
if problems:
    sys.exit('\n'.join(problems))
repo=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); out=os.path.abspath(sys.argv[1]); py=sys.executable
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, 'DO-NOT-PRINT.txt'), 'w') as warning:
    warning.write(NOTICE + '\nAll exports and variants are on hold. See parts/README.md.\n')
ALIAS={'skr2-fan-clip.stl':'fan-clip-print.stl','skr2-fan-duct.stl':'fan-duct-print.stl'}   # the fan clip's scripts write other names
SOURCE={'ratrig-y_idler.stl','x_motor_cage-9mm-dan-cernogorsky.stl'}                                                              # an input, not an output
JOBS=[('eva-fbs-9mm','build.py',['{o}']),('front-case','build.py',['{o}']),('rear-case','build.py',['{o}']),('screen-mount','build.py',['{o}']),('x-camera','build.py',['{o}']),
      ('psu-mount','build.py',['{o}','{p}/ratrig-y_idler.stl']),('x-motor-cage-9mm','build.py',['{o}','{p}/x_motor_cage-9mm-dan-cernogorsky.stl']),
      ('x-idler-9mm','build.py',['{o}']),
      ('skr2-driver-fan-clip','clip.py',['{o}']),('skr2-driver-fan-clip','duct.py',['{o}'])]
def sig(f):
    m=trimesh.load(f); v=np.round(m.vertices[np.lexsort(m.vertices.T)],3); return len(m.faces),round(float(abs(m.volume)),1),np.round(m.extents,2).tolist(),hashlib.sha1(v.tobytes()).hexdigest()[:10]
failed = False
for part,script,args in JOBS:
    p=f'{repo}/parts/{part}'; o=f'{out}/{part}-{script[:-3]}'; os.makedirs(o,exist_ok=True); t=time.time()
    r=subprocess.run([py,'-B',f'{p}/{script}']+[a.format(o=o,p=p) for a in args],capture_output=True,text=True,cwd=o)
    print(f'== {part}/{script}: exit {r.returncode}, {time.time()-t:.0f} s')
    if r.returncode:
        failed = True
        print(r.stderr.strip()[-800:])
        continue
    if part == 'eva-fbs-9mm':
        # Run separately so the part-specific build module is loaded from the FBS folder.
        check = subprocess.run([py, '-B', f'{repo}/tools/checks/eva_fbs_9mm.py', o])
        failed |= check.returncode != 0
    if part == 'x-motor-cage-9mm':
        check = subprocess.run([py, '-B', f'{repo}/tools/checks/x_motor_cage.py', o])
        failed |= check.returncode != 0
    if part == 'front-case':
        try:
            check_pi_mounts(Path(o), Path(o)/'kevin-front-case-bottom.stl')
            check_front_lid(Path(o))
        except (ValueError, OSError) as error:
            print(f'   Front case check failed: {error}')
            failed = True
    if part == 'rear-case':
        try:
            check_skr_mounts(Path(o))
            check_rear_fans(Path(o))
        except (ValueError, OSError) as error:
            print(f'   Rear case check failed: {error}')
            failed = True
    if part == 'psu-mount':
        try:
            check_psu_nuts(Path(o))
            check_psu_inlet(Path(o))
        except (ValueError, OSError) as error:
            print(f'   PSU mounting check failed: {error}')
            failed = True
    if part in ('psu-mount', 'eva-fbs-9mm', 'rear-case', 'x-camera'):
        # Flag generated parts that are absent from the current inventory.
        for g in sorted(glob.glob(f'{o}/kevin-*.stl')):
            if not os.path.isfile(os.path.join(p, os.path.basename(g))):
                print(f'   {os.path.basename(g):42s} MISSING from parts/{part}')
                failed = True
    for f in sorted(glob.glob(f'{p}/*.stl')):
        n=os.path.basename(f); g=f'{o}/{ALIAS.get(n,n)}'
        if n in SOURCE: continue
        if n in ALIAS and ALIAS[n] != 'fan-'+script[:-3]+'-print.stl': continue
        if not os.path.exists(g):
            print(f'   {n:42s} NOT PRODUCED by this script')
            failed = True
            continue
        with open(g, 'rb') as generated:
            if generated.read(80) != HEADER:
                print(f'   {n:42s} HOLD HEADER MISSING')
                failed = True
        same=open(f,'rb').read()==open(g,'rb').read(); a,b=sig(f),sig(g)
        failed |= a != b
        print(f'   {n:42s} {"identical bytes" if same else ("same mesh" if a==b else "DIFFERENT")}  faces {a[0]} vol {a[1]} mm3 size {a[2]}')
assembly = os.environ.get('KEVIN_ASSEMBLY')
carrier = [py, '-B', f'{repo}/tools/checks/y_chain.py']
failed |= subprocess.run(carrier + ([assembly] if assembly else [])).returncode != 0
print('Rebuild and geometry checks only. No physical fit or printability approval. All rebuilt STLs on HOLD.')
sys.exit(int(failed))
