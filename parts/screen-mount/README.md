# Screen mount for the front case

Holds kevin's Waveshare 4.3" DSI screen in front of the [front case](../front-case/), tilted back 45°.
**Unprinted.** Checked in the model only.

The mount on the machine now clamps to the side of the bed extrusion, in the corner the front case fills. This
one bolts to the case instead and keeps the same tilt.

| File | What |
|---|---|
| `kevin-screen-bracket.stl` | Bracket, as it prints (plate side on the bed), 121 × 60 × 29.2 mm |
| `kevin-screen-plate.stl` | The screen's back plate, as it prints (screen side on the bed), 123 × 70.6 × 6 mm |
| `preview.png` | On the case, from the side, the bracket alone, exploded, the ribbon's route, from above |
| `build.py` | Draws both: `build.py outdir` (needs `manifold3d`, `shapely`, `trimesh`) |

![preview](preview.png)

## Parts

- **Plate.** The screen's four standoffs screw to it from behind, heads recessed. It has the outline of the front
  frame (bezel) already printed for this screen, which sits on its rim. The window is wider than the old mount's
  four windows together, and a notch round the DSI connector opens into it.
- **Bracket.** A bar against the case's front wall, two cheeks that carry the plate, a rail between the cheeks top
  and bottom, and two thin webs. The bar sits on the flat band of the bottom half's front wall, so the lid lifts
  off with the screen in place.
- **Front frame.** The one drawn earlier for this screen. It is not in this repository.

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
| Lowest point (bracket) | 3.9 mm below the extrusions' underside, 12.6 mm above the table on his 16.5 mm feet |
| Plate to the lid's slotted chamfer | 6.1 mm, parallel to it, for the air into the slots |

It stands further forward than the old mount, which sat back in the corner.

## Hardware

- 3 × M3×8 cap screws, into the three hex nuts in the case's front wall.
- 4 × M3×25 countersunk screws (×30 also fits) and 4 × M3 hex nuts. These replace the front frame's M3×20 screws
  and square nuts: they pass through the frame and the plate into the cheeks.
- 4 × M2.5×6 for the screen, as before.

## Assembly

1. Drop the three nuts into the pockets in the case's front wall and screw the bracket on from the front.
2. Slide a nut into each of the four slots in the cheeks, from the outside.
3. Screw the screen to the plate from behind and plug the ribbon into the screen.
4. Hold plate, screen and front frame against the bracket and put the four long screws in from the front.

## The DSI ribbon

It leaves the lid through a notch in the lower edge of the front wall, 93 to 113 mm from the bed extrusion.

- **Outside:** out of the screen's connector, a turn inward along the back of the plate, a 45° fold, and 25 mm
  across to the notch. That space is clear of the bracket.
- **Inside:** over the Pi's Ethernet socket (the notch is 6 mm tall for that), back to the middle of the board, a
  second 45° fold, along the board above the USB sockets, and down into the Pi's display socket.
- **Length:** about 210 mm by that route, so a 250 or 300 mm ribbon (15 conductors, 1 mm pitch).

The ribbon itself is not modelled, only the openings and the space it passes through. Which way its contacts end
up facing after two folds has not been worked out.

## Print

PETG, no supports.

- **Bracket:** plate side down. The bar starts in mid-air along one edge; the cheeks and the two webs carry that
  edge in three spans of about 33 mm. Other unsupported faces: the four nut slots' ceilings (5.8 mm) and the ends
  of the screw holes.
- **Plate:** screen side down, so the head pockets open upward.

## Checked in the model

- Bracket, plate and front frame against both halves of the case, the frame parts and each other: no overlap.
- The lid lifts 40 mm with the screen in place: no overlap.
- Each nut sits centred in its pocket, and an M3×25 ends 0.6 mm past its nut.
- A driver reaches the three wall screws through the bracket.

## Not checked

- Fit on the printed front frame and the screen. The plate's holes and outline are taken from the scripts that
  drew the mount and frame in use now.
- kevin's own feet. The table clearance uses the feet in Squirrelbrain's model.
- The ribbon's folds on the real parts.

## Licence

GPL-3.0, as the rest of this repository's own work.
