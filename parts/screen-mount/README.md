# Screen plate for the front case

**FIT PRINT ONLY** · [Screen back plate for Stuart](kevin-screen-plate-A1-mini.3mf)

| Kevin | Plate on the case |
|---|---|
| ![Full printer](whole.png) | ![Openings and screw seats](front.png) |

Use the existing front bezel. The screen face of the plate lies on textured PEI.
Black Generic PETG, 0.4 mm nozzle, 0.20 mm layers, six walls, 30% gyroid,
supports off. Bambu Studio estimates 1 h 18 min and 29.05 g on the A1 mini.
[Slice and fit review](../../tools/checks/results/2026-12-29-screen-plate.txt).
The physical standoffs, bezel, screw engagement and ribbon folds need checking.
Remove the screen assembly before lifting out the Pi.

**PRINT HOLD — ALL OTHER FILES.** Only the project above has been reviewed for a fit print.

The back plate of kevin's Waveshare 4.3" DSI screen. With the screen and its front frame it closes the open front
of the [front case](../front-case/), leaning back 25° between the case's two side walls. **Unprinted.** Checked in CAD and Bambu Studio.

| File | What |
|---|---|
| **HOLD** `kevin-screen-plate.stl` | The plate, proposed orientation (screen side on the bed), 123.3 × 70.6 × 16.6 mm |
| `preview.png` | The plate from both sides, and the plate, screen and front frame in front of the case |
| `build.py` | Draws it: `build.py outdir` (needs `manifold3d`, `shapely`, `trimesh`) |

![preview](preview.png)

## Proposed assembly to validate

- The screen's four standoffs screw to the plate from behind (4 × M2.5×6, heads recessed). The upper two are
  reached through two 5.8 mm holes in the wedge.
- The front frame (bezel) already printed for this screen sits on the plate's rim. It is not in this repository.
- The three go into the case's open front together, square to the screen's face, onto four blocks on the case's
  side walls. Countersunk screws go in from the front, through the frame and the plate, into M3 hex nuts in the
  blocks: 2 × M3×25 in the lower pair, 2 × M3×30 in the upper pair. They replace the frame's M3×20 screws and
  square nuts.
- Nuts first: the lower two slide into their blocks sideways, from the middle of the open front; the upper two
  drop into their blocks from the top. The wedge covers the upper slots once the plate is on.

## The plate

- 6 mm thick, the front frame's outline, with a window behind the LCD's board for air and the ribbon.
- A notch each side of the window: one round the DSI connector, one where jumper plugs stand on the first pins
  of the Pi's GPIO header.
- A wedge along the top edge, on the back. Its top is in the plane of the front frame's top face and comes down
  to the lid's top 29 mm behind the frame's face; the lid's top stops against it. The wedge sliced without supports. Check its thin edge after printing.
- The lower back edge is cut level, 1.4 mm above the extrusions' underside, over a 1.1 mm skin of the case's
  floor.

## Where the screen ends up

| | |
|---|---|
| Tilt | 25° back from upright. The mount on the machine now is 45° |
| Top of the front frame | 71.8 mm above the extrusions' underside: 11.8 mm above the lid, 5.3 mm above the Y idler's top, 21 mm under the bed |
| Lower front edge of the front frame | 8.7 mm above the extrusions' underside, 25 mm above the table on his 16.5 mm feet |
| Lowest point | the case's floor |
| Front | the case's foot, under the frame, is 0.6 mm behind the Y idler's face and 23.4 mm in front of where the case's front wall was |
| Beside the Y idler | the frame is 6.5 mm from it, behind the case's side wall |
| Beside the head of the idler's upper M6 bolt | 0.5 mm (the plate's edge) |

## Y-chain clearance

With the **25° case mount** at modeled Y185, the moving bed bracket is 2.73 mm
from the back plate and 7.68 mm from the 123 mm wide Waveshare bezel. The end fitting
stays over 13 mm from the plate and the links over 28 mm at valid sampled positions.
The [travel check](../../tools/checks/results/2026-12-29-cad-y-chain.txt) assumes Y90
at the bed centre. Verify the actual home offset and wire slack. These measurements
do not cover the earlier 45° screen mount.

## The DSI ribbon

All inside the case: out of the screen's connector, along the back of the LCD's board inside the plate's window,
back over the Pi across GPIO pins 13 to 26, then across to the Pi's display socket. About 155 mm, so a 200 mm
ribbon (15 conductors, 1 mm pitch).

The ribbon itself is not modelled, only the space it passes through. Which way its contacts end up facing after
the folds has not been worked out.

## What was tried first

None printed. On 2026-12-25: a bracket on a 14 mm bar on the case's front wall ("not designed around the load",
the owner); a heavier bracket wrapping under the case ("chonky"); an arm on the Y idler's two bolts (rejected
with the case round it); a console on the case's bottom, with the screen at 45° on it, 44 mm past the idler
("hanging way off the front like that is gross", 2026-12-26). Each kept the case's front wall and put the screen
in front of it. Now the screen is the front wall.

## Not checked

Fit on the printed front frame and the screen (the plate's holes and outline are taken from the scripts that drew
the mount and frame in use now); the 0.5 mm each side between the frame and the case's side walls; the ribbon's
folds on the real parts; kevin's own feet.

## Licence

GPL-3.0, as the rest of this repository's own work.
