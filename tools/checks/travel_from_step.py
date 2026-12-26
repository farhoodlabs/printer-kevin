"""Reads the numbers of travel.py again from Squirrelbrain's machine model and says where they differ.
usage: travel_from_step.py occ.pkl
occ.pkl is what tools/stepbox.py writes from "RatRig_V-Minion with SB Mods 301223.step" (Printables 310673), which is not in
this repository. Points go into the case frame: X = -0.5 - x, Y = -41.2 - y, Z = z.
It also moves the model's belt tensioner, belt mount and carriage block forward against Rat Rig's Y idler (the file in
parts/psu-mount) to find where each first meets it: that is the mechanical end of the travel in his model.
Exits non-zero if a number differs by more than 0.06 mm."""
import os, sys, pickle, numpy as np, trimesh, warnings
warnings.filterwarnings('ignore')
from manifold3d import Manifold, Mesh
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import travel as tv
REPO=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def M_(t): return Manifold(Mesh(vert_properties=np.asarray(t.vertices,np.float32),tri_verts=np.asarray(t.faces,np.uint32)))
occ=[(n,np.c_[-0.5-np.asarray(c)[:,0],-41.2-np.asarray(c)[:,1],np.asarray(c)[:,2]]) for n,c in pickle.load(open(sys.argv[1],'rb'))]
def find(*keys): return [c for n,c in occ if all(k in n for k in keys)]
bad=0
def cmp(what,got,want):
    global bad
    got=np.round(np.atleast_1d(np.asarray(got,float)),2); want=np.atleast_1d(np.asarray(want,float)); ok=got.shape==want.shape and np.abs(got-want).max()<=0.06; bad+=not ok
    print('  %-58s model %-44s travel.py %-44s %s'%(what,' '.join('%.2f'%v for v in got),' '.join('%.2f'%v for v in want),'ok' if ok else 'DIFFERS'))
b=lambda c:np.r_[c.min(0),c.max(0)]
rail=find('MGN <3>/MGN15 rail')[0]; cmp('rail on the bed extrusion, Y from..to',[rail[:,1].min(),rail[:,1].max()],tv.RAIL)
cmp('carriage block, X Y Z from, X Y Z to',b(find('MGN <3>/MGN15H carriage body')[0]),tv.BLOCK)
bed=b(find('Bed <1>/VM_bed_5mm')[0]); sheet=max(c[:,2].max() for c in find('Bed <1>/id7'))
cmp('bed plate and sheet',np.r_[bed[:5],sheet],tv.BED)
area=max(find('Bed <1>/id7'),key=lambda c:np.ptp(c[:,0])); cmp('printed area on the sheet, X Y from, X Y to',np.r_[area.min(0)[:2],area.max(0)[:2]],[tv.PRINT[0],tv.PRINT[1],tv.PRINT[3],tv.PRINT[4]])
pl=find('Bed <1>/sub_plate')[0]; cmp('carriage plate, underside and top',[pl[:,2].min(),pl[:,2].max()],tv.PLATE_Z)
nuts=sorted([((c[:,0].min()+c[:,0].max())/2,(c[:,1].min()+c[:,1].max())/2) for c in find('Bed <1>/M4  Hex nut')],key=lambda t:-t[0])
for (x,y),(nx,ny) in zip(sorted(tv.M4,key=lambda t:-t[0]),nuts if nuts[1][1]>nuts[2][1] else [nuts[0],nuts[2],nuts[1]]):
    d=np.hypot(pl[:,0]-x,pl[:,1]-y); edge=d[np.abs(d-5.0)<0.06]
    cmp('bed screw at (%.0f, %.0f): its nut\'s centre'%(x,y),[nx,ny],[round(x,1),round(y,1)])
    cmp('   corners of the plate 5.00 from it (how many, how far)',[len(edge),edge.mean() if len(edge) else 0],[4,5.0])
s=find('Bed <1>/DIN 7991 M4')[0]; n=find('Bed <1>/M4  Hex nut')[0]; cmp('bed screws Z from..to; their nuts Z from..to',[s[:,2].min(),s[:,2].max(),n[:,2].min(),n[:,2].max()],[67.8,97.8,70.2,75.2])
m3=sorted([c for c in find('Bed <1>/DIN 912 M3 8') if c[:,0].min()>5],key=lambda c:c[:,1].min())
for c,(x,y) in zip(m3,sorted(tv.M3_UNDER,key=lambda t:t[1])): cmp('M3 under the plate at (%.0f, %.0f): centre, lowest point'%(x,y),[(c[:,0].min()+c[:,0].max())/2,(c[:,1].min()+c[:,1].max())/2,c[:,2].min()],[x,y,72.1])
cmp('belt mount, X Y Z from, X Y Z to (X to -30.5: its nuts)',b(find('Y tensioner <1>/y_belt_mount')[0]),[-58.5,-34.5,54.0,-31.5,19.5,76.0])
cmp('belt tensioner',b(find('Y tensioner <1>/y_belt_tensioner')[0]),[-55.4,-0.5,58.1,-34.7,24.5,67.8])
c=find('Y tensioner <1>/DIN 912 M5 50')[0]; cmp('tensioner screw: Y from..to, Z from..to',[c[:,1].min(),c[:,1].max(),c[:,2].min(),c[:,2].max()],[-25.5,29.5,58.7,67.2])
for c in find('Y tensioner <1>/DIN 912 M3 25'): cmp('belt clamp screw: X from..to, Z from..to',[c[:,0].min(),c[:,0].max(),c[:,2].min(),c[:,2].max()],[-61.5,-33.5,70.7,73.2])
nz=find('V6_FRONT_MOUNTED','Nozzle')[0]; cmp('nozzle: Y of its axis',[(nz[:,1].min()+nz[:,1].max())/2],[tv.NOZZLE_Y])
block_len=tv.BLOCK[4]-tv.BLOCK[1]; print('  travel on the rail: %.1f - %.1f = %.1f mm; kevin\'s Y range: %.0f mm'%(tv.RAIL[1]-tv.RAIL[0],block_len,tv.RAIL[1]-tv.RAIL[0]-block_len,tv.Y_MAX-tv.Y_MIN))
_i=trimesh.load(REPO+'/parts/psu-mount/ratrig-y_idler.stl'); _v=_i.vertices; idler=M_(trimesh.Trimesh(np.c_[-_v[:,0]-23.6,128.0-_v[:,2],35.75-_v[:,1]],_i.faces,process=True))
print('  moved forward against the idler (hull of each part\'s points), first contact; the firmware\'s limit is shift %+.1f:'%tv.FWD)
for key in('Y tensioner <1>/DIN 912 M5 50','Y tensioner <1>/y_belt_tensioner','Y tensioner <1>/y_belt_mount','MGN <3>/MGN15H carriage body'):
    h=M_(trimesh.convex.convex_hull(find(key)[0])); first=next((s for s in np.arange(60.0,95.01,0.5) if (idler^h.translate([0,float(s),0])).volume()>0.01),None)
    print('     %-34s %s'%(key.split('/')[-1],'not within shift +95' if first is None else 'shift %+.1f, which is Y %.1f'%(first,tv.Y_MIN+first-tv.HOME)))
print('%d numbers differ'%bad); sys.exit(1 if bad else 0)
