# Screen mount for the front case

Holds kevin's Waveshare 4.3" DSI screen in front of the [front case](../front-case/), tilted back 45°, on an arm
bolted to the frame. **Unprinted.** Checked in the model only.

| File | What |
|---|---|
| `kevin-screen-arm.stl` | Arm, as it prints (plate side on the bed), 125 × 90 × 54 mm, about 45 g |
| `kevin-screen-plate.stl` | The screen's back plate, as it prints (screen side on the bed), 123 × 70.6 × 6 mm |
| `preview.png` | On the machine, from the side, the arm alone, exploded, the ribbon's route, the arm's root |
| `build.py` | Draws both: `build.py outdir` (needs `manifold3d`, `shapely`, `trimesh`) |

![preview](preview.png)

## Why an arm on the Y idler

The mount on the machine now clamps to the side of the bed extrusion, in the corner the front case fills. The arm
the owner pointed to as the model for this (a screen arm on two M6 bolts into the base extrusion) bolts to that
same stretch. The one place left at that corner with the same pattern is the Y idler: its two M6 bolts on this
side are 30 mm apart. So the arm's root sits under those two bolts, between the idler and the case.

Two brackets that hung the screen on the case itself were drawn first and dropped the same day (2026-12-25): one
on a 14 mm bar with three screws, which the owner called "not designed around the load", and a heavier one that
wrapped under the case, which was "nowhere near as elegant".

## Parts

- **Arm.** A side plate 5.8 mm thick, 5.3 to 11.1 mm from the bed extrusion. Its root has the two M6 holes;
  forward of the case it runs behind the screen's edge nearest the idler, with a triangular window. Two tapered
  rails reach along the back of the plate to a small end piece. The four plate screws go into hex nuts in it.
- **Plate.** The screen's four standoffs screw to it from behind, heads recessed. It has the outline of the front
  frame (bezel) already printed for this screen, which sits on its rim.
- **Front frame.** The one drawn earlier for this screen. It is not in this repository.

## Load

A press on the glass acts down and back at 45°, in the plane of the side plate, so the plate takes it edge-on. By
simple statics, with the parts taken as rigid, a 20 N press on the middle of the picture's lower edge is 1.2 N·m
about the bolt pair: 40 N at each bolt, in a joint clamped by two M6. A press at the end away from the idler also
twists the arm; there the side plate lies against the idler's side face, with the case's end wall 0.2 mm behind
it. This is not a stress analysis, and how far the far end moves under a press has not been worked out.

## Where it sits

| | |
|---|---|
| Tilt | 45°, read from the old mount |
| In front of the case's front wall | 5.1 mm at the plate's top edge, 68 mm at the frame's lower edge |
| Past the front of the Y idler | 44 mm |
| Top of the front frame | 64.2 mm above the extrusions' underside: 4.2 mm above the lid, 2.3 mm below the idler's top |
| Lower edge of the front frame | 5.5 mm above the extrusions' underside, 22 mm above the table on his 16.5 mm feet |
| Lowest point (a rail behind the plate) | 4 mm below the extrusions' underside, 12.5 mm above the table |

## Hardware

- 2 × M6×16 button-head screws, in place of the idler's two M6×12 cap screws on this side. They pass through the
  arm's root and the idler into the same T-nuts. The heads, 3.3 mm tall, end inside the clearance holes in the
  case's end wall.
- 4 × M3×25 countersunk screws (×30 also fits) and 4 × M3 hex nuts, in place of the front frame's M3×20 screws
  and square nuts.
- 4 × M2.5×6 for the screen, as before.

## Assembly

1. Fit the arm before the case goes on the frame: with the case in place, the lower bolt is behind one of the
   Pi's posts. Take out the idler's two bolts on this side, put the arm's root against the idler and fit the two
   M6×16. These bolts also hold the idler, so check the Y belt's tension afterwards.
2. Mount the case. Its end wall goes in beside the arm's root.
3. Slide a nut into each of the four slots in the arm: the two in the end piece from outside, the two by the side
   plate from the middle of the plate's height.
4. Screw the screen to the plate from behind and plug the ribbon into the screen.
5. Hold plate, screen and front frame against the arm and put the four long screws in from the front.

## The DSI ribbon

It leaves the case's lid through a notch in the lower edge of the front wall, 93 to 113 mm from the bed extrusion.

- **Outside:** out of the screen's connector, a turn inward along the back of the plate, a 45° fold, and 25 mm
  across to the notch, between the two rails.
- **Inside:** over the Pi's Ethernet socket (the notch is 6 mm tall for that), back to the middle of the board, a
  second 45° fold, along the board above the USB sockets, and down into the Pi's display socket.
- **Length:** about 210 mm by that route, so a 250 or 300 mm ribbon (15 conductors, 1 mm pitch).

The ribbon itself is not modelled, only the openings and the space it passes through. Which way its contacts end
up facing after two folds has not been worked out.

## Print

PETG, no supports. Arm: plate side down, 54 mm tall. The window's two inner edges and nothing else are 45°
overhangs; the nut slots' ceilings are 5.8 mm bridges. Plate: screen side down.

## Checked in the model

- Arm, plate and front frame against both halves of the case, the frame parts and each other: no overlap, apart
  from the idler's two existing bolts, whose heads are where the arm's root goes.
- The lid lifts 40 mm with the screen in place.
- Each nut sits centred in its pocket with a clear way in; an M3×25 ends 0.6 mm past its nut.
- The button heads of the two M6 clear the case, the lid and the Pi.

## Not checked

- **The idler's side face.** Squirrelbrain's model gives the idler only as an outline: 5 mm proud of the bed
  extrusion, from 80 to 128 mm forward of the cross piece. The arm assumes that face is flat round the two bolts.
  Look at kevin's idler before printing.
- How stiff it is. Nothing here has been printed or loaded.
- Fit on the printed front frame and the screen; kevin's own feet; the ribbon's folds on the real parts.

## Licence

GPL-3.0, as the rest of this repository's own work.
