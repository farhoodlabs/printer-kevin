# Power supply mount

Two end brackets and a front cap for kevin's Mean Well UHP-350, which hangs beside the bed extrusion on the side
away from the front case. The cap can carry the camera. Drawn 2026-12-26. **Unprinted.** Checked in the model only.

The owner (2026-12-26), in the order it was said:

1. The supply hangs really low. Move it 15 mm away from the Y axis and 15 mm up, keep it clear of the Y carriage
   and the accelerometer on it, and make the front cap match the Y idler beside it.
2. "Copy the exact same shape minus the logo and any unnecessary screw holes", even if it is bigger than it
   needs to be.
3. 15 mm between the cap and the idler, for the accelerometer and its wire. Fill the unused side holes and the
   idler's cutouts. Build the camera's mount into the cap.

| File | What | As printed |
|---|---|---|
| `kevin-psu-bracket-front.stl` | Front bracket. The cap screws to its front end | rear end on the bed, 47 × 63.8 × 28 mm |
| `kevin-psu-bracket-rear.stl` | Rear bracket | front end on the bed, 47 × 63.8 × 36.3 mm |
| `kevin-psu-front-cap.stl` | Front cap: Rat Rig's Y idler, solid | front face on the bed, as their idler prints, 57.2 × 66.5 × 48 mm |
| `kevin-psu-front-cap-camera.stl` | The same cap with the camera's arm growing out of it. Print one cap or the other | rear face on the bed, 57.2 × 124 × 121.2 mm |
| `ratrig-y_idler.stl` | Rat Rig's `PP000044-y_idler_V01_20230628.stl`, unchanged: what the cap is made from | |
| `preview.png` | From the front, the side and above with a C920; the plain cap; from behind; as printed |
| `build.py` | Draws them: `build.py outdir ratrig-y_idler.stl` (needs `manifold3d`, `shapely`, `trimesh`) |

![preview](preview.png)

## What they replace

kevin's supply sits in Aldoale's "UHP-350 Power supply for RatRing V-Minion Slim Support"
([Printables 298752](https://www.printables.com/model/298752-uhp-350-power-supply-for-ratring-v-minion-slim-sup),
CC BY-ND). That licence does not let a changed copy be passed on, so the brackets are drawn from scratch and his
files are not here. These take the place of his `Front support`, `Back support` and `Front Cover`.

Kept from his supports, measured from his files, so that the hardware on the machine carries over:

- two M6 per bracket into the extrusion's two side slots, through a plate 6 mm thick, the pairs 184 mm apart;
- four M3 into the supply, through a plate 5 mm thick and 62 mm tall, 46.4 mm apart and 3.2 mm from the supply's
  ends;
- the two 2.8 mm holes in the end of the rear plate, so his back cover, IEC support and side door should go on
  as before. **Not checked:** I have not seen those three files.

## Where the supply ends up

| | Now, on his supports | On these |
|---|---|---|
| From the extrusion's side face to the supply | 32 mm | 47 mm |
| Supply's underside, from the extrusions' underside | 10.2 mm below | 4.8 mm above |
| Supply's top | 51.8 mm | 66.8 mm |
| Lowest point of the mount | 10.5 mm below | level with it (the cap, as the idler) |
| Highest point, without the camera's arm | 52 mm | 66.8 mm (the supply; the cap and the idler are 66.5) |
| Supply's front end | 11 mm in front of the idler's rear face | 0.3 mm behind it, against the cap's rear face |

The "now" column is my reading of his supports: the plate on the extrusion stands inside the Y belt with its top
0.4 mm under the belt's lower run, which fixes its height. It agrees with the supply hanging 6 mm above the table
on his 16.5 mm feet.

The last row is new with the solid cap. The cap is as deep as the idler and its front is level with the idler's,
so the supply's end can no longer stand inside it: **the supply sits 11.3 mm further back** along the extrusion
than my reading of where it is now. The brackets stay where they are on the extrusion; the rear bracket's plate
is 11.3 mm longer to reach the supply's rear screws.

## Clearances

Frame, belt and carriage are from Squirrelbrain's machine model, not from kevin.

- **The cap and the idler** are 15.0 mm apart, top to bottom, front to rear.
- **Accelerometer and its wire.** The same 15 mm wide lane, 22.2 to 37.2 mm out from the extrusion's side face,
  runs on behind the cap along the whole supply: nothing of the brackets, the cap or the supply is in it above
  33 mm from the extrusions' underside. Below that each bracket's two ribs cross it. I do not know where on the
  carriage the accelerometer sits or how far down it hangs.
- **Y belt.** It runs 6.7 to 15.7 mm out from the extrusion, lower run at about 51.4 mm. The brackets pass under
  it: under the belt nothing of theirs is higher than 33 mm. The plate on the extrusion stands inside the belt,
  as his does.
- **Carriage.** Its belt clamp reaches 31.5 mm out from the extrusion and down to 54.7 mm. The plate on the
  extrusion ends 2.6 mm under it, as on his supports. The supply starts 47 mm out and the cap 37.2 mm out, both
  outside the clamp's path.
- **Bed.** 26 mm above the supply's top. The supply's outer face is 1.5 mm outside the bed's edge, the cap's
  18 mm.

## How it goes together

1. The cap onto the front bracket, on the bench: the two tongues on the bracket's front end go into the two
   grooves in the cap's rear face, then 2 × **M3×35** from the bracket's rear end, through its length, into
   2.8 mm holes in the cap (10 mm of thread, no nuts). With the bracket already on the machine a 2.5 mm hex key
   reaches them from behind, along the supply.
2. Brackets onto the extrusion, each with its two M6 and the T-nuts already there. A straight hex key reaches
   each head through a 7 mm hole in the plate on the supply's side. Slide the front one until the cap's front
   is level with the idler's.
3. The supply onto the brackets with its four M3 from between the plates, heads on the back of the 5 mm plate.
   There is 36 mm between the plates (21 mm on his), and the upper pair are above the ribs, in the open. A 2.5 mm
   L-key reaches all four.
4. Or the other way round: brackets on the supply first, then the M6 with a 5 mm L-key between the plates.

## Front cap

It is Rat Rig's Y idler itself, moved sideways to stand 15 mm from the idler: the same height, front faces
level, both with their thick cheek on the supply's side. Changed from their part:

- **filled:** the logo; the two M8 holes through the front; the four M6 holes through the cheeks; the pulley
  bolt's hole from side to side, its nut's slot and the two pockets beside it; the belt's slot along its whole
  length; the pulley's pocket; and the slot for the end of the 30 × 60 extrusion, filled as the extrusion fills
  it in the idler (60 mm tall between the 51 mm cheeks);
- **left:** the notch in each side, 5 mm deep, which is its outline;
- **added:** in its rear face, two 2.8 mm holes for its screws and two grooves 3.3 mm deep for the bracket's
  tongues.

## Camera arm

`kevin-psu-front-cap-camera.stl` is the cap with an arm growing out of the middle of its front face and its top:
22 mm wide, edges chamfered as the cap's, leaning 45° forward, ending in the three-finger hinge of
[`../camera-arm/`](../camera-arm/) (fingers 14 mm across, 3.15 mm gaps 6.05 mm apart, 5.4 mm pivot hole for an
M5×20 and nut). The 3DO camera's housing and the [C920 adapter](../c920-webcam-adapter/) fit it.

| | |
|---|---|
| Pivot in front of the idler's and the cap's face | 64 mm |
| Pivot above the bed's surface | 19 mm |
| Pivot from the bed's centre line | 81 mm, toward the power supply |
| Hinge turned toward the bed | 20°, fixed |

- **Why the hinge is turned.** From 81 mm to one side a C920 looking straight back (its picture is about 70°
  wide) loses most of the bed's far half when the bed is forward. Turned 20° it looks at the point where the
  bed's centre line crosses the nozzle's line. The nozzle's line is my estimate from the bed's travel in the
  model, about 231 mm behind the pivot. The tilt is free as on any such hinge; the turn is printed in.
- **Room.** A C920 upright on the adapter, or leaning up to 30° toward the bed, stays in front of the bed at its
  most forward and of anything printed on it. At 45° its body reaches over the bed's front edge and the
  adapter's seat touches the arm. The arm itself passes at least 4 mm from the bed's front lower edge.
- **Cable.** Two slots through the arm take a zip tie up to 3.6 mm wide. From there: under the front edges of
  the cap and the idler, along under the front case, and up the case's outward end into the baffle, about 0.55 m
  by my tally.
- **The other way to hold the camera** is the arm in `../camera-arm/`, on the idler's two M8 bolts: 12 mm from
  the bed's centre line, no turn needed, and bolted to the frame. Use one or the other.

## Print

PETG, no supports.

- **Brackets:** on their ends, so every plate and rib is a wall; the round holes across them are the only
  overhangs.
- **Plain cap:** front face down, as their idler. Nothing overhangs (their idler has 993 mm² flatter than 45°).
- **Cap with the arm:** rear face down. Its two screw holes then stand upright, so the screws do not split the
  layers, and what leans over faces the bed and the supply: the arm at 45°, and the grooves' 4.7 mm roofs. Its
  front face comes out as a top surface, not with the bed's finish that the idler and the plain cap have.

## Not checked

- Nothing is printed.
- Where the accelerometer sits and how far down it hangs; kevin's own carriage and belt against the model's.
- Where the supply's front end is now on kevin, and what stands behind its rear end, which goes 11.3 mm back.
- His back cover, IEC support and side door on the rear bracket.
- The supply's thread depth for the M3 screws: the plate is 5 mm as his, so the screws in use now fit.
- How steady the camera is. The cap sits on the end of the front bracket, a seat 9.8 mm wide, held by its two
  M3; a knock on the camera twists it there. The arm on the idler's M8 bolts is the stiffer of the two.

## Licence

The brackets and the script: GPL-3.0, as the rest of this repository's own work.

Both caps are remixes of Rat Rig's `y_idler` (© Rat Rig), so they and the copy of their idler here are under
their licence, **CC BY-NC-SA 4.0**: see `LICENSE-CC-BY-NC-SA-4.0`.
