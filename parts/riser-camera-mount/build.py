"""kevin camera mount for the front face of the Z riser: holds an OV5640 strip camera upright in its PanzerObserver housing.

The owner, 2026-12-26: a camera "kind of like" Biny's "Webcam mount for V-minion" (Printables 763681), "same ov5640 camera
standard but maybe a different mount point, i was thinking the front side of the 3060 Z riser vertically pointing at the
bed". Biny's page is a remix of Slidr's PanzerObserver: the camera's board lies in a tray (Body_x1) under a cover with the
lens hole (Cover_x1), and the two turn together about their long axis between two lugs, on an M3 screw through each lug and
each of the cover's ears into a heat-set insert in each end of the tray. Body and cover are printed from his page unchanged.
This part replaces only his mount, which bolts to the X motor cage.

What is copied from his mount, read from his file (Mount_x1 for v-minion.stl): the lugs' inside faces 82.7 mm apart, lugs
4.0 thick and 19.6 wide, a 3.3 mm hole through each with a 6.5 mm counterbore 2.0 deep in its outer face, and a window
8.5 x 5.5 through one lug, between the hole and the plate, for the cable and its plug.
What differs, and why:
  - the axis stands 13.5 mm in front of the plate (his: 10.0). The housing's corners turn on a 12.55 mm radius, and here it
    has to face along the plate (towards the bed) and a little past it, so it is given the room to turn all the way round;
  - the window is 0.76 mm further from the hole, so that 2.0 mm of plastic is left round the counterbore (his: 1.3);
  - the plate is a strip on one T-slot, with its two M6 screws beyond the lugs, where the housing does not pass over them
    and they can be reached with the camera fitted.

Frame: the case frame of docs/frame-geometry.md (X out from the bed extrusion's side face, Y forward from the cross
piece's front face, Z up from the extrusions' underside). The riser's front face is Y 0, X 115..175; its T-slots are at
X 130 and X 160. The mount can stand at any height on the slot: Z0 below is only where it is drawn.
Prints lying on the face that goes against the riser, lugs up.
usage: build.py outdir
"""
import sys, pickle, numpy as np, trimesh
from manifold3d import Manifold, Mesh, CrossSection
SEG=96
# ---- the riser
SLOT_X=130.0                         # the front face's T-slot nearer the bed
FACE_Y=0.0
Z0=92.0                              # the plate's lower end as drawn: 2 mm above the corner plate (Z 0..90)
# ---- from Biny's mount
GAP=82.7; LUG_T=4.0; LUG_W=19.6; PIVOT_D=3.3; CBORE_D=6.5; CBORE_DEPTH=2.0
WIN_W=8.5; WIN_H=5.5
# ---- this mount
PLATE_T=4.0
AXIS_OFF=13.5                        # the axis in front of the plate's front face
LUG_R=6.95                           # the lug's rounded end beyond the axis, as his
WIN_FROM_AXIS=5.30                   # the window's nearer edge to the axis (his: 4.54)
M6_D=6.5; SCREW_OUT=9.0; END=7.0     # each M6: 9 mm beyond its lug's outer face, 7 mm from the plate's end
CORNER_R=4.0
AXIS_Y=FACE_Y+PLATE_T+AXIS_OFF
LEN=2*(END+SCREW_OUT)+2*LUG_T+GAP
LUG_Z=((Z0+END+SCREW_OUT, Z0+END+SCREW_OUT+LUG_T), (Z0+END+SCREW_OUT+LUG_T+GAP, Z0+END+SCREW_OUT+2*LUG_T+GAP))   # lower, upper
M6_Z=(Z0+END, Z0+LEN-END)
def T(m):
    g=m.to_mesh(); return trimesh.Trimesh(np.asarray(g.vert_properties)[:,:3],np.asarray(g.tri_verts),process=True)
def box(x0,y0,z0,x1,y1,z1): return Manifold.cube([x1-x0,y1-y0,z1-z0]).translate([x0,y0,z0])
def cyl_z(x,y,z0,z1,r): return Manifold.cylinder(z1-z0,r,r,SEG).translate([x,y,z0])
def cyl_y(x,z,y0,y1,r): return Manifold.cylinder(y1-y0,r,r,SEG).rotate([-90,0,0]).translate([x,y0,z])
def rounded(x0,z0,x1,z1,r):          # a rounded rectangle in X, Z as a cross-section (drawn in x, y)
    return CrossSection.batch_hull([CrossSection.circle(r,SEG).translate([x,z]) for x in (x0+r,x1-r) for z in (z0+r,z1-r)])
# the plate: X, Z outline carried from the riser's face forward
plate=Manifold.extrude(rounded(SLOT_X-LUG_W/2,Z0,SLOT_X+LUG_W/2,Z0+LEN,CORNER_R),PLATE_T).rotate([90,0,0]).translate([0,FACE_Y+PLATE_T,0])
# a lug: its X, Y outline (the plate's width at its foot, rounded about the axis at its end), carried along Z
foot=CrossSection.square([LUG_W,0.02]).translate([SLOT_X-LUG_W/2,FACE_Y+PLATE_T-0.01])
lug2d=CrossSection.batch_hull([foot,CrossSection.circle(LUG_R,SEG).translate([SLOT_X,AXIS_Y])])
part=plate
for z0,z1 in LUG_Z: part=part+Manifold.extrude(lug2d,z1-z0).translate([0,0,z0])
# pivot holes and the counterbores in the lugs' outer faces
part=part-cyl_z(SLOT_X,AXIS_Y,LUG_Z[0][0]-1,LUG_Z[1][1]+1,PIVOT_D/2)
part=part-cyl_z(SLOT_X,AXIS_Y,LUG_Z[0][0]-1,LUG_Z[0][0]+CBORE_DEPTH,CBORE_D/2)-cyl_z(SLOT_X,AXIS_Y,LUG_Z[1][1]-CBORE_DEPTH,LUG_Z[1][1]+1,CBORE_D/2)
# the cable's window, in the lower lug
WIN_Y=(AXIS_Y-WIN_FROM_AXIS-WIN_H, AXIS_Y-WIN_FROM_AXIS)
part=part-box(SLOT_X-WIN_W/2,WIN_Y[0],LUG_Z[0][0]-1,SLOT_X+WIN_W/2,WIN_Y[1],LUG_Z[0][1]+1)
# the two M6 into the slot
for z in M6_Z: part=part-cyl_y(SLOT_X,z,FACE_Y-1,FACE_Y+PLATE_T+1,M6_D/2)
t=T(part)
print('mount: watertight %s, bodies %d, %.2f cm3 (%.0f g of PETG at 1.27), case-frame bounds %s'%(t.is_watertight,len(t.split(only_watertight=False)),t.volume/1000,t.volume/1000*1.27,np.round(t.bounds,2).tolist()))
print('  %.1f long; lugs at Z %s and %s; M6 at Z %s; axis at X %.1f, Y %.1f; window Y %.2f..%.2f'%(LEN,np.round(LUG_Z[0],1).tolist(),np.round(LUG_Z[1],1).tolist(),np.round(M6_Z,1).tolist(),SLOT_X,AXIS_Y,WIN_Y[0],WIN_Y[1]))
assert t.is_watertight and len(t.split(only_watertight=False))==1
out=sys.argv[1]; t.export(f'{out}/assembled-riser-camera-mount.stl')
# as printed: the riser's face on the bed (case Y up), long way along x
p=T(part.rotate([90,0,0]).rotate([0,0,90])); p.apply_translation(-p.bounds[0]); p.export(f'{out}/kevin-riser-camera-mount.stl')
print('  as printed %s mm, the face that goes against the riser on the bed'%np.round(p.extents,1).tolist())
pickle.dump(dict(SLOT_X=SLOT_X,FACE_Y=FACE_Y,Z0=Z0,GAP=GAP,LUG_T=LUG_T,LUG_W=LUG_W,PIVOT_D=PIVOT_D,CBORE_D=CBORE_D,CBORE_DEPTH=CBORE_DEPTH,WIN_W=WIN_W,WIN_H=WIN_H,WIN_Y=WIN_Y,
                 PLATE_T=PLATE_T,AXIS_OFF=AXIS_OFF,AXIS_Y=AXIS_Y,LUG_R=LUG_R,M6_D=M6_D,M6_Z=M6_Z,LUG_Z=LUG_Z,LEN=LEN),open(f'{out}/ref.pkl','wb'))
