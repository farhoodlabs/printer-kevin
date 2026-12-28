"""kevin front case: a Squirrelbrain-style clamshell for the Pi 4, for the corner in FRONT of
the V-Minion's cross piece (stem). The Pi stands right side up on four fixed posts, its USB and Ethernet sockets toward
the cable baffle, its GPIO header toward the front and its side ports toward the back. The case has no front wall: the
screen (Waveshare 4.3inch DSI LCD on its back plate, parts/screen-mount, under the front frame already printed for it)
closes the front, leaning back 25 degrees between the two side walls (the owner, 2026-12-26: a screen, but not hanging
off the front). Its foot is 0.6 mm behind the face of the Y idler.

Profile, walls, chamfers, corner bevels, vent slots and gland seat are measured from Squirrelbrain's V-Minion
electronics enclosure (Printables 303376, CC BY-NC-SA 4.0). The frame it bolts to is measured from his full machine
model (Printables 310673, "RatRig_V-Minion with SB Mods 301223.step"); the front corner is the mirror image of the
rear one his case sits in, except that the Y idler starts 80 mm forward of the stem.

Frame (right-handed): X from the bed extrusion's side face (X=0) outward along the stem. Y from the stem's front
face (Y=0) toward the printer's front; the Pi wall is the face at Y=W. Z up from the extrusions' underside.
Both halves come from the SolidCraft designs. This script exports them and builds references for the checks.
usage: build.py outdir (requires solidcraft-cli)
"""
import shutil, subprocess, sys, pickle, numpy as np, trimesh
from manifold3d import Manifold
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from print_hold import HEADER, export_held

SEG=64
IDX0=6.0                            # the end wall stands 6 off the bed extrusion beside the Y idler
# ---- Squirrelbrain's profile
L,W,H=138.0,104.0,60.0       # his length (139.5 with the baffle rim): it stops 5.5 short of the side leg. W is where his front face
                             # stands (the baffle is placed from it); from NOSE_Y forward this case has its own front
SEAM=29.16; WALL=5.0
SET=4
SLOT_X=[27.2+6*i for i in range(15)]  # Historical positions. Twelve floor slots under the screen.
# ---- Raspberry Pi 4, right side up: u along the board from the SD end, v across it from the side ports to the GPIO edge
PI_X,PI_Y=15.6,38.5                 # case X of the SD-end edge (USB socket faces 29 from the end wall, as his), case Y of the
                                    # side-port edge
PI_ZT=18.9                          # board top: USB and Ethernet sockets at the height they have in his case (18.9..34.9)
PI_HOLES=[(3.5,3.5),(61.5,3.5),(3.5,52.5),(61.5,52.5)]   # 58 x 49, owner's Pi reamed for M3
FAN=(88.0,31.0)  # 4010, 32 mm pattern, mounted on the 4 mm internal land.
# ---- screen, set into the front. Screen frame as in parts/screen-mount/build.py: x to the viewer's right, y into the printer (the
# plate is y 0..6, the LCD in front of it), z up the plate.
TILT=25.0                           # degrees back from upright
SC_X=73.0                           # screen centre: the plate's edge is 0.5 clear of the head of the Y idler's upper M6 bolt (X 11)
SC_Y0=99.0                          # the back of the LCD's board is 1.7 in front of jumper plugs on the Pi's GPIO header (taken as
                                    # reaching 42 above the underside)
SC_Z0=34.0                          # as low as it goes with 1.1 mm of floor left under the plate and the LCD's lower screws
SC_T=6.0                            # plate thickness
SC_OUT=(61.5,-34.6,36.0,-14.34)     # the front frame: half width, bottom, top, face
SC_GAP=0.5                          # between the front frame and each side wall
SKIN=1.1                            # floor left under the plate's lower edge
NOSE_Y=79.0                         # from here forward (where the Y idler starts) both side walls are full height on the BOTTOM
SC_BEZEL=[(sx*56.5,sz*24.0) for sx in(-1,1) for sz in(-1,1)]   # the front frame's four countersunk M3, into hex nuts in blocks on the side walls
SC_NUT_LO=(7.8,10.5)                # lower pair, M3 x 25 (ends at y 10.7)
SC_NUT_UP=(12.8,15.5)               # upper pair, M3 x 30 (ends at y 15.7): 5 further back, so the nut by the baffle is clear of the
                                    # baffle seat's upper front insert (with M3 x 25 there was 0.2 mm between them)
POWER=(25.0,39.0,95.0,105.0)        # 14 x 10 floor entry for one 24 V pair. The Pi's 5 V buck goes inside the case.
POWER_TIE=(32.0,80.0)               # a tie-down bridge on the floor under the Pi, as the rear lid's
def cyl(x,y,z0,z1,r): return Manifold.cylinder(z1-z0,r,r,SEG).translate([x,y,z0])
def box(x0,y0,z0,x1,y1,z1): return Manifold.cube([x1-x0,y1-y0,z1-z0]).translate([x0,y0,z0])
ca,sa=np.cos(np.radians(TILT)),np.sin(np.radians(TILT))
MC=np.array([[-1,0,0,SC_X],[0,-ca,-sa,SC_Y0],[0,-sa,ca,SC_Z0]],float)          # screen frame -> case frame
def PC(y,z): return (SC_Y0-y*ca-z*sa, SC_Z0-y*sa+z*ca)                          # case (Y, Z) of a screen-frame (y, z)
LIP=PC(SC_OUT[3],SC_OUT[1]-0.3-1.6)  # front edge of the chin under the front frame: 0.3 clear of it, 1.6 thick
ROOF_Y=PC((SC_Z0+SC_OUT[2]*ca-H)/sa,SC_OUT[2])[0]          # where the plane of the front frame's top face comes down to the lid's top
POSTS={'A':(7.25,56.0,0,2.25,36.0),'B':(117.5,SET+WALL+4.25,90,4.25,36.0),'E':(L-10.0,33.5,180,5.0,None)}   # x, y, way the slot opens, wall behind, corbel from

def T(m):
    g=m.to_mesh(); return trimesh.Trimesh(np.asarray(g.vert_properties)[:,:3],np.asarray(g.tri_verts),process=True)
out=Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
# Preserve the native tessellation and winding in the assembly frame.
cli=shutil.which('solidcraft-cli') or '/Applications/SolidCraft.app/Contents/MacOS/solidcraft-cli'
if not Path(cli).is_file():
    sys.exit('The front case requires solidcraft-cli. Add it to PATH to export the .sc designs.')


def export_case(side):
    source=Path(__file__).resolve().with_name(f'kevin-front-case-{side}.sc')
    target=out/f'assembled-{side}.stl'
    subprocess.run([cli, 'run', str(source), '--out', str(target), '--quiet', '--chord', '0.004',
                    '--flat-faces', 'compact', '--curved-faces', 'chord'], check=True)
    data=target.read_bytes()
    if len(data)<84 or len(data)!=84+50*int.from_bytes(data[80:84], 'little'):
        raise ValueError('Expected a binary STL export from SolidCraft')
    target.write_bytes(HEADER+data[80:])
    return target


shutil.copyfile(export_case('bottom'), out/'kevin-front-case-bottom.stl')
t=trimesh.load(export_case('top'))
if not t.is_volume or t.body_count != 1:
    raise ValueError('Invalid front lid')
t.apply_transform(trimesh.transformations.rotation_matrix(np.pi,[1,0,0]))
t.apply_translation(-t.bounds[0])
export_held(t, out/'kevin-front-case-top.stl')
# ---------------- reference bodies in the case frame, for checks and pictures
def pb(u0,v0,w0,u1,v1,w1): return trimesh.creation.box(bounds=[[PI_X+u0,PI_Y+v0,PI_ZT+w0],[PI_X+u1,PI_Y+v1,PI_ZT+w1]])
# Nominal M3 passages represent the reamed board. Actual reamed diameters are unknown.
pcb=box(PI_X,PI_Y,PI_ZT-1.6,PI_X+85,PI_Y+56,PI_ZT)
for u,v in PI_HOLES:
    pcb=pcb-cyl(PI_X+u,PI_Y+v,PI_ZT-2,PI_ZT+1,1.5)
parts={'pcb':T(pcb),'usb2':pb(70.5,9.0-6.6,0,88.0,9.0+6.6,16),'usb3':pb(70.5,27.0-6.6,0,88.0,27.0+6.6,16),
       'eth':pb(67.0,45.75-8,0,88.0,45.75+8,13.5),'gpio':pb(7.1,50.0,0,57.9,55.0,8.5),'sd':pb(-2.5,22.0,-3.0,12.2,34.0,-1.6),
       'soc':pb(23.2,19.7,0,38.2,34.7,2.5),'usbc':pb(11.2-4.5,-1.5,0,11.2+4.5,6.0,3.2),'hdmi0':pb(26.0-3.6,-1.5,0,26.0+3.6,7.0,3.0),
       'hdmi1':pb(39.5-3.6,-1.5,0,39.5+3.6,7.0,3.0),'audio':pb(54.0-3.5,-2.5,0,54.0+3.5,12.0,6.0)}
fan=trimesh.creation.box(bounds=[[FAN[0]-20,FAN[1]-20,43],[FAN[0]+20,FAN[1]+20,53]]); export_held(fan, f'{out}/ref-fan.stl')
pickle.dump(dict(parts=parts,POSTS=POSTS,L=L,W=W,H=H,FAN=FAN,PI=(PI_X,PI_Y,PI_ZT),PI_HOLES=PI_HOLES,SLOT_X=SLOT_X,IDX0=IDX0,SC=(SC_X,SC_Y0,SC_Z0,SC_T),TILT=TILT,MC=MC,SC_OUT=SC_OUT,SC_GAP=SC_GAP,SKIN=SKIN,ROOF_Y=ROOF_Y,NOSE_Y=NOSE_Y,LIP=LIP,SC_BEZEL=SC_BEZEL,SC_NUT_LO=SC_NUT_LO,SC_NUT_UP=SC_NUT_UP,SEAM=SEAM,POWER=POWER,POWER_TIE=POWER_TIE),open(f'{out}/ref.pkl','wb'))
