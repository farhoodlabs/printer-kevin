"""kevin camera mount for the front face of the Z riser: holds an OV5640 strip camera upright in its PanzerObserver housing,
in the space between the riser and a spool on the spool holder.

The owner, 2026-12-26: a camera "kind of like" Biny's "Webcam mount for V-minion" (Printables 763681), "same ov5640 camera
standard but maybe a different mount point, i was thinking the front side of the 3060 Z riser vertically pointing at the
bed". Biny's page is a remix of Slidr's PanzerObserver: the camera's board lies in a tray (Body_x1) under a cover with the
lens hole (Cover_x1), and the two turn together about their long axis between two lugs, on an M3 screw through each lug and
each of the cover's ears into a heat-set insert in each end of the tray. Body and cover are printed from his page unchanged.
This part replaces only his mount, which bolts to the X motor cage.

The owner, later the same day: the spool holder is DJ_Designs' front-mounted one (Printables 548546) and the LED strip is in
the riser's side slot facing the bed. Read from DJ_Designs' file: his holder takes the front face's other slot (X 160) and
hangs the spool flat in front of this face, centred on X 185, its flange stopping 21.2 mm from the face. A 200 mm spool
covers this slot for 83 mm above and below its centre, so the camera has to live in those 21.2 mm. The first drawing
(PR #44) stood the housing in front of the plate and reached 24.5 mm at the lugs and 30 at the housing: a spool would have
hit it. Here the housing stands beside the plate, at the riser's corner nearer the bed, its back to the plate and its lens
along the face towards the bed.

What is copied from Biny's mount, read from his file (Mount_x1 for v-minion.stl): the lugs' inside faces 82.7 mm apart, lugs
4.0 thick, a 3.3 mm hole through each with a 6.5 mm counterbore 2.0 deep in its outer face, and a window 8.5 x 5.5 through
one lug, behind the housing, for the cable and its plug.
What differs, and why:
  - the lugs reach sideways from the plate, not forward, so that nothing stands in front of the housing;
  - the axis is 9.0 mm from the riser's face and 2.0 mm beyond its edge: the housing's cross-section (15.8 wide, read from
    his files) then turns from square to the riser to 25 degrees back without touching the riser, and stays 4 mm short of
    the spool. It no longer turns all the way round;
  - the window is 0.76 mm further from the hole, so that 2.0 mm of plastic is left round the counterbore (his: 1.3);
  - the plate is a strip on one T-slot, with its two M6 screws beyond the lugs, where they can be reached with the camera
    fitted.

Frame: the case frame of docs/frame-geometry.md (X out from the bed extrusion's side face, Y forward from the cross
piece's front face, Z up from the extrusions' underside). The riser's front face is Y 0, X 115..175; its T-slots are at
X 130 and X 160. The mount can stand at any height on the slot: Z0 below is only where it is drawn.
Prints lying on the face that goes against the riser, lugs up.
usage: build.py outdir
"""
import sys, pickle, numpy as np, trimesh
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from print_hold import export_held
from manifold3d import Manifold, Mesh, CrossSection
SEG=96
# ---- the riser
SLOT_X=130.0                         # the front face's T-slot nearer the bed
FACE_Y=0.0
RISER_X0=115.0                       # the face's edge nearer the bed
Z0=92.0                              # the plate's lower end as drawn: 2 mm above the corner plate (Z 0..90)
# ---- from Biny's mount
GAP=82.7; LUG_T=4.0; PLATE_W=19.6; PIVOT_D=3.3; CBORE_D=6.5; CBORE_DEPTH=2.0
WIN_W=8.5; WIN_H=5.5                 # the window: 8.5 across the housing's back, 5.5 away from it
# ---- from DJ_Designs' spool holder
SPOOL_Y=21.2                         # where a spool's flange stops, in front of the riser's face
# ---- this mount
PLATE_T=4.0
AXIS_X=RISER_X0-2.0                  # the axis: 2 mm beyond the riser's edge, towards the bed
AXIS_Y=FACE_Y+9.0                    # and 9 mm in front of its face
LUG_R=6.95                           # the lug's rounded end about the axis, as his
WIN_FROM_AXIS=5.30                   # the window's nearer edge to the axis (his: 4.54)
LUG_FLAT=2.2                         # the lug keeps its full height this far beyond the window, then falls to the plate
M6_D=6.5; SCREW_OUT=9.0; END=7.0     # each M6: 9 mm beyond its lug's outer face, 7 mm from the plate's end
CORNER_R=4.0
LEN=2*(END+SCREW_OUT)+2*LUG_T+GAP
LUG_Z=((Z0+END+SCREW_OUT, Z0+END+SCREW_OUT+LUG_T), (Z0+END+SCREW_OUT+LUG_T+GAP, Z0+END+SCREW_OUT+2*LUG_T+GAP))   # lower, upper
M6_Z=(Z0+END, Z0+LEN-END)
PLATE_X=(SLOT_X-PLATE_W/2, SLOT_X+PLATE_W/2)
WIN_X=(AXIS_X+WIN_FROM_AXIS, AXIS_X+WIN_FROM_AXIS+WIN_H)
WIN_Y=(AXIS_Y-WIN_W/2, AXIS_Y+WIN_W/2)
LUG_TOP=AXIS_Y+LUG_R
def T(m):
    g=m.to_mesh(); return trimesh.Trimesh(np.asarray(g.vert_properties)[:,:3],np.asarray(g.tri_verts),process=True)
def box(x0,y0,z0,x1,y1,z1): return Manifold.cube([x1-x0,y1-y0,z1-z0]).translate([x0,y0,z0])
def cyl_z(x,y,z0,z1,r): return Manifold.cylinder(z1-z0,r,r,SEG).translate([x,y,z0])
def cyl_y(x,z,y0,y1,r): return Manifold.cylinder(y1-y0,r,r,SEG).rotate([-90,0,0]).translate([x,y0,z])
def rounded(x0,z0,x1,z1,r):          # a rounded rectangle in X, Z as a cross-section (drawn in x, y)
    return CrossSection.batch_hull([CrossSection.circle(r,SEG).translate([x,z]) for x in (x0+r,x1-r) for z in (z0+r,z1-r)])
def dot(x,y): return CrossSection.square([0.02,0.02]).translate([x-0.01,y-0.01])
# the plate: X, Z outline carried from the riser's face forward
plate=Manifold.extrude(rounded(PLATE_X[0],Z0,PLATE_X[1],Z0+LEN,CORNER_R),PLATE_T).rotate([90,0,0]).translate([0,FACE_Y+PLATE_T,0])
# a lug: its X, Y outline, carried along Z. Flat on the riser's plane from under the axis to the plate's far edge; round about
# the axis; full height to just beyond the window; from there straight down to the plate's front at its far edge
lug2d=CrossSection.batch_hull([CrossSection.circle(LUG_R,SEG).translate([AXIS_X,AXIS_Y]),
                               dot(AXIS_X-LUG_R+0.01,FACE_Y+0.01),dot(WIN_X[1]+LUG_FLAT,LUG_TOP-0.01),
                               dot(PLATE_X[1]-0.01,FACE_Y+PLATE_T-0.01),dot(PLATE_X[1]-0.01,FACE_Y+0.01)])
part=plate
for z0,z1 in LUG_Z: part=part+Manifold.extrude(lug2d,z1-z0).translate([0,0,z0])
# pivot holes and the counterbores in the lugs' outer faces
part=part-cyl_z(AXIS_X,AXIS_Y,LUG_Z[0][0]-1,LUG_Z[1][1]+1,PIVOT_D/2)
part=part-cyl_z(AXIS_X,AXIS_Y,LUG_Z[0][0]-1,LUG_Z[0][0]+CBORE_DEPTH,CBORE_D/2)-cyl_z(AXIS_X,AXIS_Y,LUG_Z[1][1]-CBORE_DEPTH,LUG_Z[1][1]+1,CBORE_D/2)
# the cable's window, in the lower lug, behind the housing
part=part-box(WIN_X[0],WIN_Y[0],LUG_Z[0][0]-1,WIN_X[1],WIN_Y[1],LUG_Z[0][1]+1)
# the two M6 into the slot
for z in M6_Z: part=part-cyl_y(SLOT_X,z,FACE_Y-1,FACE_Y+PLATE_T+1,M6_D/2)
t=T(part)
print('mount: watertight %s, bodies %d, %.2f cm3 (%.0f g of PETG at 1.27), case-frame bounds %s'%(t.is_watertight,len(t.split(only_watertight=False)),t.volume/1000,t.volume/1000*1.27,np.round(t.bounds,2).tolist()))
print('  %.1f long; lugs at Z %s and %s; M6 at X %.1f, Z %s; axis at X %.1f, Y %.1f; window X %.2f..%.2f, Y %.2f..%.2f; %.2f mm short of a spool\'s flange'%(LEN,np.round(LUG_Z[0],1).tolist(),np.round(LUG_Z[1],1).tolist(),SLOT_X,np.round(M6_Z,1).tolist(),AXIS_X,AXIS_Y,WIN_X[0],WIN_X[1],WIN_Y[0],WIN_Y[1],SPOOL_Y-t.bounds[1][1]))
assert t.is_watertight and len(t.split(only_watertight=False))==1
out=sys.argv[1]; export_held(t, Path(out) / 'assembled-riser-camera-mount.stl')
# as printed: the riser's face on the bed (case Y up), long way along x
p=T(part.rotate([90,0,0]).rotate([0,0,90])); p.apply_translation(-p.bounds[0]); export_held(p, Path(out) / 'kevin-riser-camera-mount.stl')
print('  as printed %s mm, the face that goes against the riser on the bed'%np.round(p.extents,1).tolist())
pickle.dump(dict(SLOT_X=SLOT_X,FACE_Y=FACE_Y,RISER_X0=RISER_X0,Z0=Z0,GAP=GAP,LUG_T=LUG_T,PLATE_W=PLATE_W,PLATE_X=PLATE_X,PIVOT_D=PIVOT_D,CBORE_D=CBORE_D,CBORE_DEPTH=CBORE_DEPTH,
                 WIN_W=WIN_W,WIN_H=WIN_H,WIN_X=WIN_X,WIN_Y=WIN_Y,PLATE_T=PLATE_T,AXIS_X=AXIS_X,AXIS_Y=AXIS_Y,LUG_R=LUG_R,LUG_TOP=LUG_TOP,M6_D=M6_D,M6_Z=M6_Z,LUG_Z=LUG_Z,LEN=LEN,
                 SPOOL_Y=SPOOL_Y),open(f'{out}/ref.pkl','wb'))
