"""Historical check for 37947a3 (2026-12-26). Use the matching assembly and builds.

Can a hex nut be pushed into each of the front case bottom's fifteen nut seats, and does the seat still hold it?
usage: front_case_nuts.py front-case-build [older-assembled-bottom.stl]
The seats are the ones build.py cut (ref.pkl): three for the lid, four for the screen, four for the Pi (M2.5: 5.0 across
flats, 2.0 thick) and four for the relay (M3: 5.5 across flats, 2.4 thick). For each one:
  - the slot is measured in the file with a 0.1 mm slice of the nut: its depth at the seat, and its depth and width 1 mm
    inside its mouth. The face the screw pulls the nut against is found this way, so an older bottom is judged by its own slots;
  - the nut is moved in half-millimetre steps along the slot, a corner leading, from 26 mm out to the screw's line, and the
    volume it shares with the BOTTOM is taken at every step. The relay's nuts are pushed along the case's floor, as a finger
    does it; the others go in 0.15 mm under the face they are pulled against. The way in has to be free from where the whole
    nut is outside the slot's mouth; "free from" is how far out it stays free;
  - somewhere along that run the nut has to lift 40 mm straight up without touching the BOTTOM: the lid is off;
  - at the seat it is turned 30 degrees, and pushed 1 mm the way the screw pulls it: it must not be able to do either;
  - the same way in and up is taken against the Pi and the relay's stand-in: 0 means that nut's way is not through a board.
With a second file the same is run on that bottom (build-frame, as build.py writes `assembled-bottom.stl`), to show what the
check says about the slots as they were until 2026-12-26."""
import sys, pickle, numpy as np, trimesh, warnings
warnings.filterwarnings('ignore')
from manifold3d import Manifold, Mesh
def M_(t): return Manifold(Mesh(vert_properties=np.asarray(t.vertices,np.float32),tri_verts=np.asarray(t.faces,np.uint32)))
d=sys.argv[1]+'/'; R=pickle.load(open(d+'ref.pkl','rb'))
boards=M_(trimesh.util.concatenate(list(R['parts'].values())+[trimesh.load(d+'ref-relay.stl')]))
def hexp(T,af,th,u=0.0,w=0.0,turn=0.0):          # a hex prism in the slot's frame: u out along the slot, w along the screw
    r=af/np.sqrt(3); return Manifold.cylinder(th,r,r,6).rotate([0,0,turn]).translate([u,0,w]).transform(T)
def slab(T,wd,th,u,w): return Manifold.cube([0.1,wd,th]).translate([u,-wd/2,w]).transform(T)
def free(body,B): return (B^body).volume()<0.005
def span(f,at,lo,hi,step=0.05):
    """The free interval of w round `at`, by stepping a 0.1 slice."""
    a=b=at
    while a-step>=lo and f(a-step): a-=step
    while b+step<=hi and f(b+step): b+=step
    return a,b+0.1
def run(label,path):
    Ball=M_(trimesh.load(path)); bad=0; print(label)
    for s in R['NUTS']:
        T,reach,h,(af,th),floor=s['T'],s['reach'],s['h'],s['nut'],s['track']=='floor'
        o=T[:,3]; B=Ball^Manifold.cube([90,90,140]).translate([o[0]-45,o[1]-45,o[2]-50])      # the BOTTOM round this seat
        r=af/np.sqrt(3)
        a,b=span(lambda w:free(hexp(T,af,0.1,0,w),B),h-0.4,-2.0,h+2.0)        # the slot at the seat: b is the face the nut is pulled against
        w0=0.02 if floor else b-th-0.15
        us=np.arange(0.0,26.01,0.5); vol=np.array([(B^hexp(T,af,th,u,w0)).volume() for u in us]); ok_u=vol<0.01
        lay=[i for i,u in enumerate(us) if u>=reach+r+0.5 and ok_u[i]]         # where the whole nut is outside the mouth and free
        why=''; lift=wb=float('nan'); ul=far=-1.0
        if not lay: why='no room for the nut outside the mouth'
        else:
            i0=lay[0]; hit=[i for i in range(i0) if not ok_u[i]]
            if hit: why='meets the BOTTOM %.1f mm out, sharing %.3f mm3'%(us[hit[-1]],vol[hit[-1]])
            else:
                i1=i0
                while i1+1<len(us) and ok_u[i1+1]: i1+=1
                far=us[i1]; ups=np.arange(2.0,40.01,2.0)
                for i in range(i0,i1+1):                                       # the first place along the run from which it lifts out
                    lift=max((B^hexp(T,af,th,us[i],w0).translate([0,0,dz])).volume() for dz in ups)
                    if lift<0.01: ul=us[i]; break
                if ul<0: why='cannot be lifted out anywhere along the run'
                else: wb=max([(boards^hexp(T,af,th,u,w0)).volume() for u in us[:i+1]]+[(boards^hexp(T,af,th,ul,w0).translate([0,0,dz])).volume() for dz in ups])
        turned=(B^hexp(T,af,th,0,w0,30.0)).volume(); pulled=(B^hexp(T,af,th,0,b-th+1.0)).volume()
        um=reach-1.0; c,e=span(lambda w:free(slab(T,af,0.1,um,w),B),b-0.4,-2.0,h+2.0)
        wd=af
        while wd<af+3.0 and free(slab(T,wd+0.1,th,um,b-th-0.15),B): wd+=0.1
        if not why and not(turned>0.3 and pulled>5.0): why='the seat does not hold the nut'
        bad+=bool(why)
        print('  %-21s %s; seated %.3f; turned 30 degrees %.2f, pulled 1 mm %.2f (both must be more than 0)  %s'%(s['what'],
              'on the floor' if floor else 'under its face',vol[0],turned,pulled,'ok' if not why else 'FAILS: '+why))
        if not why: print('  %-21s way in free from %.1f mm out; lifted straight up from %.1f mm out %.3f; the same way with the Pi and relay fitted %.3f'%('',far,ul,lift,wb))
        print('  %-21s slot %.2f deep at the seat for a %.1f nut; 1 mm inside its mouth %.2f deep and %.1f wide, for %.1f across flats'%('',b-a,th,e-c,wd,af))
    print('  %d of %d seats fail'%(bad,len(R['NUTS']))); return bad
bad=run('this build:',d+'assembled-bottom.stl')
if len(sys.argv)>2: run('the older bottom, same nuts and the same ways in:',sys.argv[2])
sys.exit(1 if bad else 0)
