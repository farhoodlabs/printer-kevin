# Screen mount for the front case

Holds kevin's Waveshare 4.3" DSI screen in front of the [front case](../front-case/), tilted back 45°.
**Unprinted.** Checked in the model only.

The mount on the machine now clamps to the side of the bed extrusion, in the corner the front case fills. This
one bolts to the case instead and keeps the same tilt.

| File | What |
|---|---|
| `kevin-screen-bracket.stl` | Bracket, as it prints (plate side on the bed), 121 × 60 × 66.7 mm, about 97 g |
| `kevin-screen-plate.stl` | The screen's back plate, as it prints (screen side on the bed), 123 × 70.6 × 6 mm |
| `preview.png` | On the case, from the side, the bracket alone, exploded, the ribbon's route, from below |
| `build.py` | Draws both: `build.py outdir` (needs `manifold3d`, `shapely`, `trimesh`) |

![preview](preview.png)

## Parts

- **Plate.** The screen's four standoffs screw to it from behind, heads recessed. It has the outline of the front
  frame (bezel) already printed for this screen, which sits on its rim. The window is wider than the old mount's
  four windows together, and a notch round the DSI connector opens into it.
- **Bracket.** A seat that follows the case's front, and four ribs from it to the back of the plate. See below.
- **Front frame.** The one drawn earlier for this screen. It is not in this repository.

## Drawn round the load

The first bracket (2026-12-25, never printed) hung the screen from a 14 mm bar on the front wall with one row of
three screws, and the two cheeks that carried the screen were not over any of them. The owner: "definitely not
designed around the load". This one starts from where the load goes.

A press on the glass acts square to it, down and back at 45°. Through the middle of the screen that line passes
20 mm below the flat band of the case's front wall, under the case. So:

- **The seat wraps the case's front.** It sits on the flat band of the bottom half's front wall, runs down the
  wall's sloped foot and goes 17 mm back under the floor. A press turns the bracket into the floor and the wall in
  plain bearing.
- **Two rows of screws.** Three into the front wall as before, and three down through the case's floor into the
  lip under it, 24 mm behind and 22 mm below the first row. The second row holds the bracket when the screen is
  lifted or caught from below.
- **Four ribs fill the wedge.** Each runs from the seat to the back of the plate over the plate's whole height.
  The outer two also hold the plate's screws.
- **Nothing bears on the lid.** It lifts off with the screen in place.
- **By the bed extrusion the lip is left out,** from 30 mm inward, because the power wires come up through the
  case's floor there. That end sits on the band and the sloped foot only.

Simple statics, with the parts taken as rigid. This is not a stress analysis, and how much PETG gives is not in it.

| Load | First bracket | This one |
|---|---|---|
| 20 N press on the middle of the picture's lower edge | 128 N pulling on the three wall screws, on a 7 mm arm | The lip presses up on the floor with 37 N; 51 N of shear across the wall screws |
| 30 N knock down on the screen's front edge | 290 N pulling on the three wall screws | 85 N on the floor; 115 N of shear |
| 30 N lift at the screen's front edge | 290 N, prying on the 14 mm bar | 85 N across the three floor screws |

The load still ends in the case, which hangs on the frame by four M5 screws; the fourth, in the bed extrusion's
upper slot, was added for this.

## Where it sits

Measured in the model, against the case and Squirrelbrain's frame:

| | |
|---|---|
| Tilt | 45°, read from the old mount (its two frame bolts are 21.2 mm apart both along and across the plate) |
| In front of the case's front wall | 5.1 mm at the plate's top edge, 68 mm at the frame's lower edge |
| Past the front of the Y idler | 44 mm |
| Beside the Y idler | 3.5 mm |
| Top of the front frame | 64.2 mm above the extrusions' underside: 4.2 mm above the lid, 2.3 mm below the idler's top |
| Bed's carriage plate, when the bed is forward | passes 11.8 mm above |
| Lowest point (the lip under the case) | 6 mm below the extrusions' underside, 10.5 mm above the table on his 16.5 mm feet |
| Plate to the lid's slotted chamfer | 6.1 mm, parallel to it, for the air into the slots |

It stands further forward than the old mount, which sat back in the corner.

## Hardware

- 3 × M3×8 cap screws, into the three hex nuts in the case's front wall.
- 3 × M3×8 screws and 3 × M3 hex nuts for the floor. The screws go in from inside the case; the nuts slide into
  the lip from behind.
- 4 × M3×25 countersunk screws (×30 also fits) and 4 × M3 hex nuts. These replace the front frame's M3×20 screws
  and square nuts: they pass through the frame and the plate into the outer ribs.
- 4 × M2.5×6 for the screen, as before.

## Assembly

The bracket goes on before the Pi goes in, because the floor screws are under the Pi.

1. Slide a nut into each of the four slots in the outer ribs, from the outside. Do this first: once the bracket
   is on the case, the Y idler is 4.5 mm from the upper slot on that side and a nut no longer goes in.
2. Drop three nuts into the pockets in the case's front wall and slide three into the lip from behind.
3. Slide the bracket onto the case from the front. Put the three floor screws in from inside the case, then the
   three wall screws from the front.
4. Screw the screen to the plate from behind and plug the ribbon into the screen.
5. Hold plate, screen and front frame against the bracket and put the four long screws in from the front.

The screen and plate come off again from the front without touching the bracket.

## The DSI ribbon

It leaves the lid through a notch in the lower edge of the front wall, 93 to 113 mm from the bed extrusion.

- **Outside:** out of the screen's connector, a turn inward along the back of the plate, a 45° fold, and 25 mm
  across to the notch, between two ribs. That space is clear of the bracket.
- **Inside:** over the Pi's Ethernet socket (the notch is 6 mm tall for that), back to the middle of the board, a
  second 45° fold, along the board above the USB sockets, and down into the Pi's display socket.
- **Length:** about 210 mm by that route, so a 250 or 300 mm ribbon (15 conductors, 1 mm pitch).

The ribbon itself is not modelled, only the openings and the space it passes through. Which way its contacts end
up facing after two folds has not been worked out.

## Print

PETG, no supports.

- **Bracket:** plate side down, 66.7 mm tall. The seat starts in mid-air along one edge; the four ribs carry that
  edge in three spans of 31 to 33 mm. Other unsupported faces: the nut slots' ceilings (5.8 mm) and the ends of
  the screw holes.
- **Plate:** screen side down, so the head pockets open upward.

## Checked in the model

- Bracket, plate and front frame against both halves of the case, the frame parts and each other: no overlap.
- The bracket slides straight onto the case from the front, and the lid lifts 40 mm with the screen in place.
- Each nut sits centred in its pocket, and the floor nuts have a clear way in from behind. An M3×25 ends 0.6 mm
  past its nut.
- A driver reaches the three wall screws between the ribs. The floor screws' heads clear the Pi.
- The power entry and the space under the floor round it are clear of the bracket.

## Not checked

- Fit on the printed front frame and the screen. The plate's holes and outline are taken from the scripts that
  drew the mount and frame in use now.
- How stiff it is. Nothing here has been printed or loaded.
- kevin's own feet. The table clearance uses the feet in Squirrelbrain's model.
- The ribbon's folds on the real parts.

## Licence

GPL-3.0, as the rest of this repository's own work.
