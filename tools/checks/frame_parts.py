"""Frame parts round the two corners beside the cross piece, as convex hulls of each part's corner points, for the clash checks.
usage: frame_parts.py occ.pkl frame.pkl
occ.pkl is what tools/stepbox.py writes from Squirrelbrain's machine model, "RatRig_V-Minion with SB Mods 301223.step"
(Printables 310673); the file is stored whole inside cad/kevin-printer.sc, see cad/README.md. Points go into the case frame: X = -0.5 - x, Y = -41.2 - y, Z = z."""
import sys, pickle, numpy as np, trimesh
occ=pickle.load(open(sys.argv[1],'rb'))
def toC(c): return np.c_[-0.5-c[:,0], -41.2-c[:,1], c[:,2]]
frame=[]
want=('3060 270','3060 115','3060 345','cast_corner','3030 Corner Plate','DIN 912 M6','y_idler','side_legs','joining_plate','M6 Washer','3030 Nut','rubber_feet','MGN15H','sub_plate','VM_bed','Z_DRIVE','SIDE_BRACE','PULLEY_PLATE','MOTOR_ARM')
box=np.array([[-60,-60,-10],[230,170,130]])
for name,c in occ:
    leaf=name.split('/')[-1]
    if not any(w in leaf for w in want): continue
    C=toC(c)
    if (C.max(0)<box[0]).any() or (C.min(0)>box[1]).any() or len(C)<4: continue
    try: h=trimesh.convex.convex_hull(C)
    except Exception: continue
    frame.append(('/'.join(name.split('/')[-2:]),h))
print('frame parts:',len(frame))
pickle.dump(frame,open(sys.argv[2],'wb'))
