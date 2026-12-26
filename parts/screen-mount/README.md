# Screen plate for the front case's console

The back plate of kevin's Waveshare 4.3" DSI screen. It lies on the console of the [front case](../front-case/),
tilted back 45°, and closes it. **Unprinted.** Checked in the model only.

| File | What |
|---|---|
| `kevin-screen-plate.stl` | The plate, as it prints (screen side on the bed), 123 × 70.6 × 6 mm |
| `preview.png` | The case with its console and the screen on it |
| `build.py` | Draws it: `build.py outdir` (needs `manifold3d`, `shapely`, `trimesh`) |

![preview](preview.png)

## How it goes together

- The screen's four standoffs screw to the plate from behind (4 × M2.5×6, heads recessed).
- The front frame (bezel) already printed for this screen sits on the plate's rim. It is not in this repository.
- 4 × M3×25 countersunk screws (×30 also fits) go in from the front, through the frame and the plate, into
  4 × M3 hex nuts in the console's cheeks. They replace the frame's M3×20 screws and square nuts.
- Nuts: the two in the cheek away from the idler slide in from outside. The two in the cheek by the idler slide in
  from the middle of the plate's height, before the plate goes on.

## Where the screen ends up

| | |
|---|---|
| Tilt | 45°, read from the mount on the machine now |
| Top of the front frame | 64.2 mm above the extrusions' underside: 4.2 mm above the lid, 2.3 mm below the Y idler's top |
| Lower edge of the front frame | 5.5 mm above the extrusions' underside, 22 mm above the table on his 16.5 mm feet |
| Lowest point | the console's floor, level with the case's floor |
| Front of the frame | 68 mm in front of the case's front wall, 44 mm past the Y idler |
| Beside the Y idler | 1.5 mm (the frame), 2.5 mm (the console's cheek) |

## The DSI ribbon

- **In the console:** out of the screen's connector, a turn inward along the back of the plate, a 45° fold, and
  25 mm across to a notch in the lower edge of the lid's front wall, 91 to 111 mm from the bed extrusion.
- **In the case:** over the Pi's Ethernet socket (the notch is 6 mm tall for that), back to the middle of the
  board, a second 45° fold, along the board above the USB sockets, and down into the Pi's display socket.
- **Length:** about 210 mm by that route, so a 250 or 300 mm ribbon (15 conductors, 1 mm pitch).

The ribbon itself is not modelled, only the openings and the space it passes through. Which way its contacts end
up facing after two folds has not been worked out.

## What was tried first

All on 2026-12-25, none printed: a bracket on a 14 mm bar on the case's front wall ("not designed around the
load", the owner); a heavier bracket wrapping under the case ("chonky"); an arm on the Y idler's two bolts
(rejected with the case round it). Each treated the screen as something to hang on a finished case. The console
makes it part of the case.

## Not checked

Fit on the printed front frame and the screen (the plate's holes and outline are taken from the scripts that drew
the mount and frame in use now); the ribbon's folds on the real parts; kevin's own feet.

## Licence

GPL-3.0, as the rest of this repository's own work.
