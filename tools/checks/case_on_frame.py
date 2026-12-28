"""Getting each case on and its lid off with the frame's own hardware in place: what holds what, and what has to come off first.
usage: case_on_frame.py front-case-build rear-case-build screen-mount-build [his-case.model]
The build folders are what each part's build.py wrote. The fixed things are written out here with the numbers of
docs/frame-geometry.md: the corner plate and its M6 heads (10 mm round, standing 9 off the cross piece), the cross piece and
column, the bed extrusion, the joining plate under them, the two legs of the cast corner bracket, and for the front case the
Y idler (Rat Rig's file, in parts/psu-mount) with its two M6 heads, the screen's plate and the LCD; for the rear case the
Y motor, the Z drive and the Y endstop switch. The switch is a box from Squirrelbrain's model (to 18.5 out, 125.8 to 135.6 back,
from 1 mm over the lid): it stands over the rear lid's corner. kevin homes without it; whether it is still on the machine is not
known, so it is listed and not counted as a fault. The rear case is taken in its own build frame, which mirrors the corner.
  - Each BOTTOM is moved 6 mm from its place in each of the six directions, in 1 mm steps, and the volume it shares with every
    fixed thing is taken: a direction is free if nothing is met.
  - The front BOTTOM is then taken along its way on, in 1 mm steps, with the idler's two M6 out: down 8 mm out and 27 mm forward
    of its place, in to 5.3 mm out (between the idler's flange and the side leg), back to 6 mm forward, in against the bed
    extrusion, back onto the corner plate's three lower heads. And once more with the idler's bolts left in.
  - Each LID is raised 45 mm in 1 mm steps the same way, and against the bed and its carriage (travel.py) at both ends of
    the Y travel: the carriage runs 4 mm over both lids' edges, so the bed has to be at the other end.
his-case.model is `3D/3dmodel.model` unzipped from Squirrelbrain's V-Minion_Case_1.0.3mf (Printables 303376), which holds his
cable baffle. With it the baffle is put in its seat, and then pulled 3.5 mm outward, which is out of the seat. Without it
that part is skipped, and the script says so.
Exits non-zero if anything except the seated baffle holds a lid down, or if the front BOTTOM's way on meets anything. Issue #28."""
import os, sys, re, pickle, numpy as np, trimesh, warnings
warnings.filterwarnings('ignore')
from manifold3d import Manifold, Mesh
REPO=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import travel as tv     # the bed and what moves with it
def M_(t): return Manifold(Mesh(vert_properties=np.asarray(t.vertices,np.float32),tri_verts=np.asarray(t.faces,np.uint32)))
def box(x0,y0,z0,x1,y1,z1): return Manifold.cube([x1-x0,y1-y0,z1-z0]).translate([x0,y0,z0])
def cyl_y(x,z,y0,y1,r): return Manifold.cylinder(y1-y0,r,r,48).rotate([-90,0,0]).translate([x,y0,z])
def cyl_x(y,z,x0,x1,r): return Manifold.cylinder(x1-x0,r,r,48).rotate([0,90,0]).translate([x0,y,z])
fd,rd,sd=[a+'/' for a in sys.argv[1:4]]; his=sys.argv[4] if len(sys.argv)>4 else None
L,SEAT_Z=138.0,32.5                                    # both cases: the baffle end, and the height of the baffle's centre
def corner(extra):
    """What both corners share, in the frame of the case that sits there."""
    d={'side leg':box(145,-60,0,192.5,30,20),'table':box(-200,-200,-40,300,300,-16.5),'corner plate':box(55,0,0,145,3,90),'cross piece and column':box(0,-30,0,145,0,120),'bed extrusion':box(-30,-200,0,0,200,60),'joining plate':box(-30,-30,-4,60,30,0),
       'cast corner bracket (its two legs)':box(0,0,30.7,35.5,7.5,59.2)+box(0,0,30.7,7.5,35.5,59.2)}
    for x,z in((70,15),(100,15),(130,15),(130,45),(130,75)): d['corner plate bolt head at %d out, %d up'%(x,z)]=cyl_y(x,z,3.0,9.0,5.0)
    d.update(extra); return d
baffle=None
if his:
    t=open(his).read(); best=None
    for m in re.finditer(r'<object\s+[^>]*>(.*?)</object>',t,re.S):
        if '<mesh>' not in m.group(1): continue
        V=np.array(re.findall(r'<vertex x="([-\d.eE+]+)" y="([-\d.eE+]+)" z="([-\d.eE+]+)"',m.group(1)),float)
        F=np.array(re.findall(r'<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"',m.group(1)),int)
        if len(V) and np.allclose(np.ptp(V,axis=0),[38,38,20],atol=0.1): best=(V-V.min(0),F)
    assert best,'no 38 x 38 x 20 part in that file'
    baffle=lambda gy:M_(trimesh.Trimesh(np.c_[L-1.5+best[0][:,2],gy-19+best[0][:,0],SEAT_Z-19+best[0][:,1]],best[1],process=True))   # flange in the seat
_i=trimesh.load(REPO+'/parts/psu-mount/ratrig-y_idler.stl'); _v=_i.vertices
idler=M_(trimesh.Trimesh(np.c_[-_v[:,0]-23.6,128.0-_v[:,2],35.75-_v[:,1]],_i.faces,process=True))
sref=pickle.load(open(sd+'ref.pkl','rb')); screen=M_(trimesh.load(sd+'assembled-plate.stl'))
for q in sref['lcd'].values(): screen=screen+M_(q)
cases=[('FRONT LID',fd+'assembled-top.stl',fd+'assembled-bottom.stl',104.0-37.0,
        corner({'Y idler':idler,'idler bolt head, lower':cyl_x(90,15,5.0,11.0,5.0),'idler bolt head, upper':cyl_x(90,45,5.0,11.0,5.0),'screen plate and LCD':screen})),
       ('REAR LID',rd+'build-frame-top.stl',rd+'build-frame-bottom.stl',136.0-37.0,
        corner({'Y endstop switch, if it is fitted':box(-6,125.8,61.0,18.5,135.6,77.5),'Y motor':box(0,140,33,10,190,80),'Z drive':box(141,0,20,200,75,94)}))]
steps=np.arange(0.0,45.01,1.0); bad=0
DIRS=(('outward, away from the bed extrusion',(1,0,0)),('toward the bed extrusion',(-1,0,0)),('away from the cross piece',(0,1,0)),('toward the cross piece',(0,-1,0)),('up',(0,0,1)),('down',(0,0,-1)))
for name,top,bot,gy,fixed in cases:
    B=M_(trimesh.load(bot)); what=name.split()[0]+' BOTTOM'
    fx={k:m for k,m in fixed.items() if 'screen' not in k}
    print('%s, moved 6 mm from its place in 1 mm steps with every bolt in place (in place it shares at most %.3f mm3 with anything):'%(what,max((B^m).volume() for m in fx.values()))); free=[]
    for dn,dv in DIRS:
        hit=None
        for d in range(1,7):
            q=[(k,(B.translate([dv[0]*d,dv[1]*d,dv[2]*d])^m).volume()) for k,m in fx.items()]; q=[(k,v) for k,v in q if v>0.01]
            if q: hit=(d,q); break
        if hit: print('   %-38s meets at %d mm: %s'%(dn,hit[0],', '.join('%s (%.1f)'%kv for kv in hit[1])))
        else: print('   %-38s free'%dn); free.append(dn)
    print('   so it %s'%('does not go on or come off by one straight move' if not free else 'goes on and comes off '+' or '.join(free)))
    if not free:
        way=[(8.0,27.0,60.0),(8.0,27.0,0.0),(5.3,27.0,0.0),(5.3,6.0,0.0),(0.0,6.0,0.0),(0.0,0.0,0.0)]; pts=[]
        for p0,p1 in zip(way[:-1],way[1:]):
            n=int(round(max(abs(a-b) for a,b in zip(p0,p1)))); pts+=[tuple(a+(b-a)*i/n for a,b in zip(p0,p1)) for i in range(n)]
        pts.append(way[-1])
        for label,skip in(('with the idler\'s two M6 out',('idler bolt head',)),('with the idler\'s two M6 left in',())):
            fy={k:m for k,m in fx.items() if not any(w in k for w in skip)}; worst={}
            for q in pts:
                for k,m in fy.items():
                    v=(B.translate(list(q))^m).volume()
                    if v>0.01 and v>worst.get(k,(0,))[0]: worst[k]=(v,q)
            print('   its way on %s, %d steps: %s'%(label,len(pts),'shares nothing with anything' if not worst else 'MEETS '+'; '.join('%s (%.1f mm3 at %.1f out, %.1f forward, %.0f up)'%(k,v,*q) for k,(v,q) in worst.items())))
            if not skip: continue
            bad+=bool(worst)
    T=M_(trimesh.load(top)); fixed=dict({'its BOTTOM':B},**fixed)
    print('%s, raised 0 to 45 mm in 1 mm steps: the most it shares with each fixed thing, and at what lift'%name)
    def line(k,m,expect=False):
        global bad
        v=[(T.translate([0,0,float(dz)])^m).volume() for dz in steps]; i=int(np.argmax(v)); first=[dz for dz,q in zip(steps,v) if q>0.01]
        hold=bool(first); bad+=hold and not expect
        print('   %-42s %9.3f mm3%s'%(k,v[i],'' if not hold else ' at %d mm; first touches at %d mm%s'%(steps[i],first[0],'  (expected: see below)' if expect else '  HOLDS THE LID')))
    for k,m in fixed.items(): line(k,m,'if it is fitted' in k)
    front=name.startswith('FRONT')
    for y,ok in((tv.Y_MIN,front),(tv.Y_MAX,not front)):
        m=tv.union(tv.at(tv.shift(y),groups=('bed','carriage','belt')))
        if not front: m=m.mirror([0,1,0]).translate([0,-30.0,0])      # into the rear case's own frame
        line('bed and carriage with the bed at Y %.0f'%y,m,not ok)
    print('   so: the bed goes to the %s before this lid comes off'%('back (Y %.0f)'%tv.Y_MIN if front else 'front (Y %.0f)'%tv.Y_MAX))
    if baffle:
        b=baffle(gy); scr=Manifold()
        for sy in(-16,16): scr=scr+cyl_x(gy+sy,SEAT_Z+16,L-6.5,L+1.5,1.5)
        line('cable baffle in its seat',b,True); line('its two upper screws (M3 x 8)',scr,True); line('cable baffle pulled 3.5 mm outward',b.translate([3.5,0,0]))
        for sy in(-16,16):
            for sz in(-16,16):
                q=cyl_x(gy+sy,SEAT_Z+sz,L-6.5,L+1.5,1.5); v=(T^q).volume()+(B^q).volume(); bad+=v>0.01
                if v>0.01: print('   baffle screw at %.0f, %.1f: an M3 x 8 shares %.3f mm3 with the case: ITS HOLE IS NOT CLEAR'%(gy+sy,SEAT_Z+sz,v))
        print('   the four baffle screws (M3 x 8) in their holes with the lid down: clear unless listed above')
        print('   so: the baffle comes out of its seat before the lid comes off')
    else: print('   cable baffle: SKIPPED, his case file was not given')
print('%d faults: fixed things other than the seated baffle that hold a lid down, or a BOTTOM that cannot be put on'%bad); sys.exit(1 if bad else 0)
