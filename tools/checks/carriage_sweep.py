"""The bed, its carriage, their screws and the belt mount, swept through the whole Y travel against every part drawn for kevin.
usage: carriage_sweep.py out [bezel-frame.stl]
`out` is the folder tools/verify.py built into. The moving parts are tools/checks/travel.py; this needs nothing from outside.
bezel-frame.stl is the screen's printed front frame, which is not in this repository: without it the frame is skipped, and
the script says so. The LCD and the screen's plate are always in.
For each fixed part: the moving part that comes nearest over firmware Y -6 to 185, the gap, the Y at which it is nearest, the
same with 2 mm more travel at both ends, and the gap to the space a print can fill. A gap of 0 means they share volume.
Exits non-zero if anything shares volume with the bed, the carriage or the belt mount inside the firmware's range. Issue #30."""
import os, sys, pickle, numpy as np, trimesh, warnings
warnings.filterwarnings('ignore')
from manifold3d import Manifold, Mesh
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import travel as tv
def M_(t): return Manifold(Mesh(vert_properties=np.asarray(t.vertices,np.float32),tri_verts=np.asarray(t.faces,np.uint32)))
o=sys.argv[1]+'/'; bez=sys.argv[2] if len(sys.argv)>2 else None
L=lambda p:M_(trimesh.load(o+p))
def rear(p):                                      # the rear case is built in its own frame, which mirrors the corner: Y = -30 - y
    t=trimesh.load(o+p); return M_(trimesh.Trimesh(np.c_[t.vertices[:,0],-30.0-t.vertices[:,1],t.vertices[:,2]],t.faces[:,::-1],process=False))
sref=pickle.load(open(o+'screen-mount-build/ref.pkl','rb')); lcd=Manifold()
for q in sref['lcd'].values(): lcd=lcd+M_(q)
fixed=[('front case bottom',L('front-case-build/assembled-bottom.stl')),('front case lid',L('front-case-build/assembled-top.stl')),
       ('screen plate',L('screen-mount-build/assembled-plate.stl')),('LCD',lcd)]
if bez:
    b=trimesh.load(bez); v=b.vertices; b=trimesh.Trimesh(np.c_[v[:,0],v[:,2]-14.34,-v[:,1]+0.7],b.faces,process=False); b.apply_transform(np.vstack([sref['M'],[0,0,0,1]]))
    fixed.append(('screen front frame',M_(b)))
fixed+=[('rear case bottom',rear('rear-case-build/build-frame-bottom.stl')),('rear case lid',rear('rear-case-build/build-frame-top.stl')),
        ('camera arm on the idler',L('camera-arm-build/assembled-arm.stl')),('supply bracket, front',L('psu-mount-build/assembled-bracket-front.stl')),
        ('supply bracket, rear',L('psu-mount-build/assembled-bracket-rear.stl')),('supply (stand-in)',L('psu-mount-build/ref-psu.stl')),
        ('supply front cap',L('psu-mount-build/assembled-front-cap.stl')),('camera arm on the cap',L('psu-mount-build/assembled-cap-camera-arm.stl'))]
MOVE=('bed','carriage','belt')
sw=tv.swept(groups=MOVE); sw2=tv.swept(tv.HOME-tv.OVER,tv.FWD+tv.OVER,groups=MOVE); pr=tv.swept(groups=('print',)); pr2=tv.swept(tv.HOME-tv.OVER,tv.FWD+tv.OVER,groups=('print',)); asdrawn={n:m for n,g,m in tv.parts()}
print('firmware Y %.0f to %.0f; bed plate front edge at Y %.1f at most, carriage plate front at %.1f, the M4 nearest the front case at X %.0f Y %.1f'%(tv.Y_MIN,tv.Y_MAX,tv.BED[4]+tv.FWD,tv.M4[1][1]+5+tv.FWD,tv.M4[0][0],tv.M4[0][1]+tv.FWD))
if not bez: print('screen front frame: SKIPPED, its file was not given')
print('%-24s | %-34s %7s %8s | %-10s | %-12s | %s'%('fixed part','nearest moving part','gap mm','at Y','2 mm over','print space','print, 2 mm over'))
bad=0; rows=[]
for name,f in fixed:
    g,n,v=tv.nearest(f,sw); g2,n2,v2=tv.nearest(f,sw2); gp,_,vp=tv.nearest(f,pr); gp2,_,vp2=tv.nearest(f,pr2)
    ys=np.arange(tv.Y_MIN,tv.Y_MAX+0.01,1.0); d=[asdrawn[n].translate([0,float(tv.shift(y)),0]).min_gap(f,80.0) for y in ys]; ymin=ys[int(np.argmin(d))]
    bad+=v>1e-6; rows.append((g,name,n,ymin))
    fmt=lambda gap,vol:'%7.2f'%gap if vol<=1e-6 else 'SHARES %.1f mm3'%vol
    print('%-24s | %-34s %7s %8.0f | %-10s | %-12s | %s'%(name,n,fmt(g,v),ymin,fmt(g2,v2),fmt(gp,vp) if gp<60 else '  over 60',fmt(gp2,vp2) if gp2<60 else '  over 60'))
g,name,n,y=min(rows); print('closest pair inside the firmware\'s range: %s and %s, %.2f mm, at Y %.0f'%(name,n,g,y))
print('%d fixed parts share volume with the bed, the carriage or the belt mount'%bad); sys.exit(1 if bad else 0)
