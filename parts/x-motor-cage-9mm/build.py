"""kevin X motor cage for a 9 mm belt, with the mount for the X drag chain's base.

The cage is Dan Cernogorsky's `x_motor_cage v1` from his "Ratrig V-Minion 9mm X Belt (Mod)" (Printables 297798,
CC BY-NC-SA 4.0), unchanged but for three things. Squirrelbrain's ZX drag chains put the chains' base (his ZX_BASE) on top of
his own motor cage, at the rear: two M3 x 16 from above through the base into square M3 nuts that slide into the cage from its
rear face. Dan's cage has no holes and no nut slots there, so the base cannot be fitted to it (the owner, 2026-12-26: "the 9mm
motor block for X needs modification for the mount for the cable chain"). Added here, where Squirrelbrain's cage has them:
  - two 3.4 mm holes down through the top deck, 16 mm apart, 4.6 mm in from the rear face;
  - two slots for M3 square nuts under them, open at the rear face: 5.8 wide, 3.0 tall, 7.5 deep, as his;
  - a pad 0.5 mm thick on the deck in front of the rear lip, so that the base lies flat. His deck is level at the lip's
    height; Dan's (and Rat Rig's) drops 0.5 mm in front of a 5 mm lip, and the screws stand at the lip's edge, so the base
    would rock on it when they go in.
Nothing of Squirrelbrain's mesh is used: the holes and slots are the numbers below, read from his model.

Frame: the case frame of docs/frame-geometry.md, with the cage where Squirrelbrain's machine model has his (X out along the
gantry from the bed extrusion's side, Y forward, Z up). The print file is in Dan's own orientation: rear face on the bed.
usage: build.py outdir x_motor_cage-9mm-dan-cernogorsky.stl
"""
import sys, pickle, numpy as np, trimesh
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from print_hold import export_held
from manifold3d import Manifold, Mesh
SEG=64
# ---- where Dan's file sits on the machine: file (x, y, z) -> case (PLACE_T[0] - x, z + PLACE_T[1], y + PLACE_T[2]).
# Fitted to Squirrelbrain's cage in his machine model and set flush with its two sides, its rear face and its underside.
PLACE_T=(124.768,-92.976,218.697)
REAR_Y=-95.976                      # the cage's rear face: on the bed as it prints
DECK_Z=239.697                      # top of the rear lip (measured on Dan's file as placed); Squirrelbrain's whole deck is at this height
# ---- his chain base's two screws, from his model
SCREW_X=(116.75,132.75); SCREW_Y=-91.35
HOLE_D=3.4; HOLE_Z0=230.0           # M3 x 16 from the base's top: its end is at Z 231.7
NUT_W=5.8; NUT_Z=(232.2,235.2); NUT_Y1=-88.44      # the slot for an M3 square nut (5.5 x 5.5 x 1.8), as in his cage
PAD_Y=(-91.2,-86.5)                 # the lip ends at Y -91.0; the base's tongue reaches Y -86.6
def M_(t): return Manifold(Mesh(vert_properties=np.asarray(t.vertices,np.float32),tri_verts=np.asarray(t.faces,np.uint32)))
def T(m):
    g=m.to_mesh(); return trimesh.Trimesh(np.asarray(g.vert_properties)[:,:3],np.asarray(g.tri_verts),process=True)
def box(x0,y0,z0,x1,y1,z1): return Manifold.cube([x1-x0,y1-y0,z1-z0]).translate([x0,y0,z0])
def cyl_z(x,y,z0,z1,r): return Manifold.cylinder(z1-z0,r,r,SEG).translate([x,y,z0])
out,srcf=sys.argv[1],sys.argv[2]
src=trimesh.load(srcf,process=True)
TO_CASE=np.array([[-1,0,0,PLACE_T[0]],[0,0,1,PLACE_T[1]],[0,1,0,PLACE_T[2]]],float)     # a turn, not a mirror
assert abs(np.linalg.det(TO_CASE[:,:3])-1)<1e-9
dan=M_(src).transform(TO_CASE)
b=T(dan).bounds; assert abs(b[0][1]-REAR_Y)<0.01, b
# the pad: the deck's own outline just under its surface, carried up to the lip's height
under=dan^box(b[0][0]-1,PAD_Y[0],DECK_Z-1.5,b[1][0]+1,PAD_Y[1],DECK_Z-1.1)
pad=Manifold.extrude(under.project(),1.5).translate([0,0,DECK_Z-1.5])
cage=dan+pad
for x in SCREW_X:
    cage=cage-cyl_z(x,SCREW_Y,HOLE_Z0,DECK_Z+2,HOLE_D/2)
    cage=cage-box(x-NUT_W/2,REAR_Y-1,NUT_Z[0],x+NUT_W/2,NUT_Y1,NUT_Z[1])
t=T(cage); d=T(dan)
print('cage: watertight %s, bodies %d, %.1f cm3 (Dan\'s: %.1f), case-frame bounds %s'%(t.is_watertight,len(t.split(only_watertight=False)),t.volume/1000,d.volume/1000,np.round(t.bounds,2).tolist()))
print('  added by the pad %.1f mm3, taken by the holes and slots %.1f mm3'%((cage-dan).volume(),(dan-cage).volume()))
assert t.is_watertight and len(t.split(only_watertight=False))==1
export_held(t, Path(out) / 'assembled-x-motor-cage.stl')
BACK=np.linalg.inv(np.vstack([TO_CASE,[0,0,0,1]]))[:3]                # into Dan's file frame again: rear face down
p=T(cage.transform(BACK)); p.apply_translation(-p.bounds[0]); export_held(p, Path(out) / 'kevin-x-motor-cage-9mm.stl')
print('  as printed %s mm, rear face on the bed'%np.round(p.extents,1).tolist())
pickle.dump(dict(SCREW_X=SCREW_X,SCREW_Y=SCREW_Y,HOLE_D=HOLE_D,HOLE_Z0=HOLE_Z0,NUT_W=NUT_W,NUT_Z=NUT_Z,NUT_Y1=NUT_Y1,REAR_Y=REAR_Y,DECK_Z=DECK_Z,PAD_Y=PAD_Y,PLACE_T=PLACE_T),open(f'{out}/ref.pkl','wb'))
