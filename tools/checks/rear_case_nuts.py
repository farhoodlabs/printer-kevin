"""Historical check for 37947a3 (2026-12-26). Use the matching assembly and builds.

Can an M3 hex nut be pushed into each of the rear case bottom's eight nut seats, and does the seat still hold it?
usage: rear_case_nuts.py rear-case-build [older-build-frame-bottom.stl]
For each seat an M3 nut (5.5 across flats, 2.4 thick) is moved in half-millimetre steps from 26 mm out to the screw's line,
a corner leading, and the volume it shares with the BOTTOM is taken at every step. The board's four nuts are pushed along
the case's floor, as a finger does it; the lid's four go in at the height of their slots. At the seat the nut is then
turned 30 degrees: it must not be able to. With a second file the same is run on that bottom, to show what the check says
about the one printed on 2026-12-26 (issue #31)."""
import sys, pickle, numpy as np, trimesh, warnings
warnings.filterwarnings('ignore')
from manifold3d import Manifold, Mesh
def M_(t): return Manifold(Mesh(vert_properties=np.asarray(t.vertices,np.float32),tri_verts=np.asarray(t.faces,np.uint32)))
AF,TH=5.5,2.4
def nut(x,y,z,ang,u,turn=0.0):
    return Manifold.cylinder(TH,AF/np.sqrt(3),AF/np.sqrt(3),6).rotate([0,0,turn]).translate([u,0,z]).rotate([0,0,ang]).translate([x,y,0])
d=sys.argv[1]+'/'; R=pickle.load(open(d+'ref.pkl','rb'))
def run(label,path):
    B=M_(trimesh.load(path)); bad=0
    print(label)
    for x,y,z,ang,reach,what in R['NUTS']:
        zn=z+0.02 if what=='board' else z+3.0-TH-0.15          # on the floor; or just under the slot's roof
        worst=(0.0,None)
        for u in np.arange(26.0,-0.01,-0.5):
            v=(B^nut(x,y,zn,ang,u)).volume()
            if v>worst[0]: worst=(v,u)
        seat=(B^nut(x,y,zn,ang,0.0)).volume(); turned=(B^nut(x,y,zn,ang,0.0,30.0)).volume()
        ok=worst[0]<0.01 and turned>1.0; bad+=not ok
        print('  %-5s nut at x %6.1f y %6.1f, slot floor %5.2f: on the way in shares at most %6.3f mm3%s; seated %.3f; turned 30 degrees %.2f (must be more than 0)  %s'%(what,x,y,z,worst[0],'' if worst[1] is None else ' (%.1f mm out)'%worst[1],seat,turned,'ok' if ok else 'FAILS'))
    print('  %d of %d seats fail'%(bad,len(R['NUTS']))); return bad
bad=run('this build:',d+'build-frame-bottom.stl')
if len(sys.argv)>2: run('the older bottom, same nuts and the same way in:',sys.argv[2])
sys.exit(1 if bad else 0)
