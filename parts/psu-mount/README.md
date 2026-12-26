# Power supply mount

Two end brackets and a front cap for kevin's Mean Well UHP-350, which hangs beside the bed extrusion on the side
away from the front case, and a camera arm that screws onto the cap. Drawn 2026-12-26. **Unprinted.** Checked in
the model only.

The owner (2026-12-26), in the order it was said:

1. The supply hangs really low. Move it 15 mm away from the Y axis and 15 mm up, keep it clear of the Y carriage
   and the accelerometer on it, and make the front cap match the Y idler beside it.
2. "Copy the exact same shape minus the logo and any unnecessary screw holes", even if it is bigger than it
   needs to be.
3. 15 mm between the cap and the idler, for the accelerometer and its wire. Fill the unused side holes and the
   idler's cutouts. Build the camera's mount into the cap.
4. Not as one piece ("gross", and its printability "criminal"): make the arm removable, and no supports.

| File | What | As printed |
|---|---|---|
| `kevin-psu-bracket-front.stl` | Front bracket. The cap screws to its front end | rear end on the bed, 47 × 63.8 × 28 mm |
| `kevin-psu-bracket-rear.stl` | Rear bracket | front end on the bed, 47 × 63.8 × 36.3 mm |
| `kevin-psu-front-cap.stl` | Front cap: Rat Rig's Y idler, solid, with two small holes in its face for the arm | front face on the bed, as their idler prints, 57.2 × 66.5 × 48 mm |
| `kevin-psu-cap-camera-arm.stl` | Camera arm, on two screws in the cap's face. Leave it off and the cap is complete | lying on its lower edge, 22 × 113.6 × 19 mm |
| `ratrig-y_idler.stl` | Rat Rig's `PP000044-y_idler_V01_20230628.stl`, unchanged: what the cap is made from | |
| `preview.png` | From the front and the side with a C920; the cap with the arm off; the arm and its screws; the arm as printed; the cap's chamber for the DC leads; the nut slots in a bracket's plate |
| `build.py` | Draws them: `build.py outdir ratrig-y_idler.stl` (needs `manifold3d`, `shapely`, `trimesh`) |

![preview](preview.png)

## What they replace

kevin's supply sits in Aldoale's "UHP-350 Power supply for RatRing V-Minion Slim Support"
([Printables 298752](https://www.printables.com/model/298752-uhp-350-power-supply-for-ratring-v-minion-slim-sup),
CC BY-ND). That licence does not let a changed copy be passed on, so the brackets are drawn from scratch and his
files are not here. These take the place of his `Front support`, `Back support` and `Front Cover`.

Kept from his supports, measured from his files, so that the hardware on the machine carries over:

- two M6 per bracket into the extrusion's two side slots, through a plate 6 mm thick, the pairs 184 mm apart;
- four M3 for the supply, through a plate 5 mm thick and 62 mm tall, 46.4 mm apart (how they hold is below: the
  supply has no threads);
- the two 2.8 mm holes in the end of the rear plate, so his back cover, IEC support and side door go on as
  before. Checked in the model on 2026-12-26 for the back cover and the side door
  ([`tools/checks/psu_back_cover.py`](../../tools/checks/psu_back_cover.py)): no overlap with the new rear
  bracket or the supply, his two long screws line up with the two holes, and the cover ends 5 mm short of the Y
  motor cage's rear end, 11.3 mm further back than on his supports. His files are exported pulled apart along
  the supply; that script says by how much. **Not checked:** his IEC support, which I have not seen.

## Where the supply ends up

| | Now, on his supports | On these |
|---|---|---|
| From the extrusion's side face to the supply | 32 mm | 47 mm |
| Supply's underside, from the extrusions' underside | 10.2 mm below | 4.8 mm above |
| Supply's top | 51.8 mm | 66.8 mm |
| Lowest point of the mount | 10.5 mm below | level with it (the cap, as the idler) |
| Highest point, without the camera arm | 52 mm | 66.8 mm (the supply; the cap and the idler are 66.5) |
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
3. The supply onto the brackets: a hex nut into each of the four slots in the plates' ends, then four **M3×8**
   from the supply's cover side, through its slots. See "How the supply is held".
4. Or the other way round: brackets on the supply first, then the M6 with a 5 mm L-key between the plates.
5. The camera arm, at any time: its foot on the cap's face, two M3×16 from the front. A hex key reaches both
   heads straight from the front, through the tunnels in the arm's root.

## How the supply is held

From [Mean Well's drawing](https://www.meanwell.com/Upload/PDF/UHP-350%28R%29/UHP-350-spec.pdf) (page 5), read
on 2026-12-26 after the audit asked (issue #24): the supply's four mountings are **open 3.3 mm slots** in its
base, 214 × 46.4 mm apart, 3 mm from each end and 7.8 mm from each side. They are not threaded. Mean Well mean a
screw to go in from the cover side into a threaded plate behind the base. Until then this README had the screws
going into threads in the supply, and the holes 3.2 mm from its ends.

- **Nuts:** four plain M3 hex nuts, 2.4 mm thick. Each slides into a slot in the end of a plate, a corner
  leading, and sits on the screw's line with 2 mm of plastic between it and the supply and 2.4 mm behind it (a
  pad on the plate's back). It cannot turn or fall through. The front pair are shut in by the cap. The rear
  pair can slide back out of the plate's end until their screws are started (his back cover only partly covers
  the lower one), so start those screws before moving anything. The self-locking nuts of his parts list are
  4 mm tall and do not fit.
- **Screws:** four **M3×8** socket heads from the supply's cover side, through its slots and the plate. M3×10
  also fits. **Not M3×12 or longer:** an M3×16, which his list gives, reaches 9.5 mm past the nut and into the
  lane kept clear for the accelerometer.
- **Order:** nuts in, the supply against the plates, screws from outside with a 2.5 mm hex key. Nothing has to
  be reached between the plates. The rear pair go in before his back cover, which covers them.

## DC leads

The supply's DC terminals (TB2 and TB3 on the drawing, two +V and two −V) are at one end, the mains terminals
at the other. With the mains end at the rear, where Aldoale's cover with the IEC inlet is, the DC end is at the
front, 0.3 mm behind the cap. The terminal screws face the supply's cover side, about 5.5 mm from the end, and
are reached from outside with the cap on. The leads leave through the end face. The solid cap of 2026-12-26
left them nowhere to go (issue #25); Aldoale's front cover leaves 19 mm there.

The cap now has a chamber in its rear face, which the supply hides:

| | |
|---|---|
| Across the supply's thickness | 30 mm: from 0.5 mm outside the supply's outer face to 1.5 mm short of its face on the bracket |
| In front of the supply's end | 28 mm |
| Height | from the cap's underside to 56 mm; the terminals are between 21 and 51 mm whichever way up the supply hangs |
| Open | to the rear and below |
| Cap left round it | 15.9 mm on the outer side, 11.3 mm on the bracket's side, 20 mm in front, 4 mm above |

The leads come out of the supply's end, turn down inside the chamber, leave under the cap and run under the
15 mm gap, the idler and the bed extrusion to the front case's power entry in its floor. Checked with a bundle
10 × 10 mm (four 4.5 mm leads): it touches nothing. From the front, the top and both sides the cap is unchanged.

Connect the leads with the cap off, then push the cap on over them.

## Front cap

It is Rat Rig's Y idler itself, moved sideways to stand 15 mm from the idler: the same height, front faces
level, both with their thick cheek on the supply's side. Changed from their part:

- **filled:** the logo; the two M8 holes through the front; the four M6 holes through the cheeks; the pulley
  bolt's hole from side to side, its nut's slot and the two pockets beside it; the belt's slot along its whole
  length; the pulley's pocket; and the slot for the end of the 30 × 60 extrusion, filled as the extrusion fills
  it in the idler (60 mm tall between the 51 mm cheeks);
- **left:** the notch in each side, 5 mm deep, which is its outline;
- **added:** in its rear face, two 2.8 mm holes for its screws, two grooves 3.3 mm deep for the bracket's
  tongues, and a chamber for the supply's DC leads ("DC leads", below); in its front face, two 2.8 mm holes 12.5 mm deep for the camera arm, 12 mm apart, one above the
  other, 11.6 mm to the bed's side of its middle.

## Camera arm

`kevin-psu-cap-camera-arm.stl` is a part of its own, drawn from scratch. Its foot, 22 × 26 mm, sits on the flat of
the cap's front face, as near the bed as that flat goes, and two **M3×16** go through it from the front into the
cap's two holes (12 mm of thread, no nuts; 4 mm of plastic under each head). It ends in the three-finger hinge
of DJ_Designs' 3DO camera arm (Printables 608858): fingers 14 mm across, 3.15 mm gaps 6.05 mm apart, a 5.4 mm pivot hole
for an M5×20 and nut. The 3DO camera's housing and the [C920 adapter](../c920-webcam-adapter/) fit it.

| | |
|---|---|
| Pivot in front of the idler's and the cap's face | 73 mm |
| Pivot above the bed's surface | 14 mm |
| Pivot from the bed's centre line | 69 mm, toward the power supply |

- **Room.** A C920 upright on the adapter, or leaning up to 30° toward the bed, stays clear of the bed through
  its whole travel and of anything printed on it. At 45° its body reaches into the space a print at the bed's
  front edge can fill. The arm itself passes 6.3 mm from the bed plate's front lower edge at firmware Y 185,
  and 11.7 mm from a print; with 2 mm more travel than the firmware allows, 5.0 mm.
  **The pivot went 15 mm forward on 2026-12-26** (the owner: "yes move the pivot the 15mm, if i hate it i'll take
  the camera off"). The arm had been placed for a bed whose front edge stops 143 mm forward of the cross piece;
  it goes to 157.4 mm (issue #30; `docs/frame-geometry.md`, "The bed's travel"). With the pivot 58 mm in front
  of the face the arm was 0.8 mm from the bed plate and a C920 was clear only to 15°.
- **Where the camera looks.** Straight back, from 69 mm to one side (DJ_Designs' arm looks straight back from
  53 mm to the other side). At the nozzle's line, 231 mm from the pivot in Squirrelbrain's model, a
  C920 (70° across) sees 163 mm to each side: the bed's whole width, with 1 mm to spare on the far side, and
  the bed takes up a little over half of the picture. The first drawing of this arm, when it was part
  of the cap, had its hinge turned 20° toward the bed. A turned hinge cannot lie flat on the bed, so it is gone.
  An arm that stands on the cap 20° askew would look at the bed's middle and print the same way; it is not
  drawn.
- **Cable.** Two slots through the arm take a zip tie up to 3.6 mm wide. From there: under the front edges of
  the cap and the idler, along under the front case, and up the case's outward end into the baffle, about 0.5 m
  by my tally.
- **This is the only camera mount.** An arm on the Y idler's two M8 bolts was drawn as the other way to hold
  the camera; the owner dropped it on 2026-12-26 ("ditch the one that mounts to the Y idler"). It is in the
  repository's history.

## Print

PETG, no supports. Nothing in any of the four leans over the bed.

- **Brackets:** on their ends, so every plate and rib is a wall; the round holes across them are the only
  overhangs.
- **Cap:** front face down, as their idler. Its holes stand upright, and the chamber is open upward and to one
  side, so it is walls only. Nothing on the cap is flatter than their own 5 mm chamfer along the top of the
  front face, at 45°.
- **Camera arm:** lying on its lower edge, the one that faces forward and down on the machine, with the hinge's
  pin level. It is 19 mm tall. From the side it is one outline with a straight lower edge, so every other face
  is a wall or faces up: the foot, the upper edge, the fingers and their gaps. What is left:
  - the 2 mm chamfer along the two bed edges, at 45°;
  - the pivot hole, 5.4 mm, which lies level and has a pointed top so that it does not sag onto the bolt;
  - the two screw tunnels, 6.2 mm, which rise from the bed at 49°;
  - the two screw seats inside the tunnels, rings 1.4 mm wide;
  - the zip-tie slots, whose roofs are pointed (two 45° walls) so that they are not bridges;
  - the hinge's round end, which leaves the bed at 50° on a small heel and not as the underside of a cylinder.
  The heel is on the side the camera never swings to (it would have to lean 105° away from the bed).
  The lower edge is the one seen from the front, so it gets the bed's finish, as the cap's face does.

## Not checked

- Nothing is printed.
- Where the accelerometer sits and how far down it hangs; kevin's own carriage and belt against the model's.
- Where the supply's front end is now on kevin, and what stands behind its rear end, which goes 11.3 mm back.
- His IEC support on the back cover (the cover and the side door are checked, see above).
- The supply itself: its base's thickness (2 mm assumed, for the screw length), the room for an M3 head in
  each corner, which way up it hangs, and where exactly its four DC terminals are. The terminals' places are
  scaled from Mean Well's drawing, not measured.
- The leads kevin has: their size, their lugs, and where they leave Aldoale's front cover now.
- How steady the camera is. The cap sits on the end of the front bracket, a seat 9.8 mm wide, held by its two
  M3; a knock on the camera twists it there.
- How often the arm can come off and go back on before the two threads in the cap wear. They are threads cut in
  plastic by the screws.

## Licence

The brackets, the camera arm and the script: GPL-3.0, as the rest of this repository's own work.

The cap is a remix of Rat Rig's `y_idler` (© Rat Rig), so it and the copy of their idler here are under their
licence, **CC BY-NC-SA 4.0**: see `LICENSE-CC-BY-NC-SA-4.0`.
