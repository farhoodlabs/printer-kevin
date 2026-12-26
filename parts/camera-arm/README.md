# Camera arm on the Y idler

An arm that holds a webcam in front of the bed from the two M8 bolts in the front face of the Y idler. It is
optional: the front case and the screen do not need it. Drawn 2026-12-26. **Unprinted.** Checked in the model only.

| File | What |
|---|---|
| `kevin-camera-arm.stl` | The arm, as it prints (the face that sits on the idler on the bed), 55.4 × 106 × 65 mm, about 59 g |
| `preview.png` | On the machine with a C920, the cord wrap, from the front, the cable's way to the Pi, as it prints |
| `build.py` | Draws it: `build.py outdir` (needs `manifold3d`, `shapely`, `trimesh`) |

![preview](preview.png)

## Why a new arm

kevin's camera hangs from DJ_Designs' arm, "3DO usb camera mount for Ratrig V-Minion"
([Printables 608858](https://www.printables.com/model/608858-3do-usb-camera-mount-for-ratrig-v-minion), CC BY-NC).
That arm bolts to the side of the Y idler with the idler's two M6 bolts, on the side where the front case now
stands 1 mm away. This arm takes the idler's front face instead and keeps his hinge, so everything that fits his
arm fits this one.

## How it mounts

- The idler is held to the end of the bed extrusion by two M8×30 socket head screws through its front face, heads
  in 13.5 mm counterbores, 30 mm apart. The arm's base sits on that face and two **M8×50** take their place, heads
  flush in the base. There is 5 mm of plastic under each head, so the M8×50 reaches as far into the extrusion as
  the M8×30 did.
- Swap them one at a time and the idler never comes loose; its four M6 side bolts stay in.
- The upper screw goes in through a 14.4 mm hole through the arm's root.

## Cameras

The arm ends in a three-finger GoPro-style hinge with the dimensions of his: fingers 14 mm across, 3.15 mm gaps
6.05 mm apart, a 5.4 mm pivot hole for an M5×20 and nut.

- **3DO camera:** his housing, baseplate and clamp, unchanged. They are not in this repository.
- **Logitech C920 or C930e:** [`../c920-webcam-adapter/`](../c920-webcam-adapter/), which screws into the camera's
  tripod thread.

## Where the camera ends up

| | This arm | His arm |
|---|---|---|
| Pivot in front of the idler's face | 58 mm | 63 mm |
| Pivot above the bed's surface | 6 mm | 7 mm |
| Pivot from the bed's centre line | 12 mm, toward the power supply | 52 mm, toward the front case |

The 12 mm keeps a C920's body, 94 mm wide, 4 mm short of the screen's picture.

A C920 upright on the adapter, or leaning up to 30° toward the bed, stays in front of the bed at its most forward
and of anything printed on it. At 45° its body reaches over the bed's front edge.

## The cable

- **Cord wrap.** Two pegs on the side away from the screen, 55.6 mm apart, each 20 mm long with a ledge at its end
  on the side away from the other peg. One turn is about 165 mm. The pegs take ten turns of a 3.8 mm cable in two
  layers, 1.6 m. By my tally the camera needs about 0.45 m to reach the Pi, so a C920's 1.5 m cable leaves 1.05 m
  (seven turns) and a C930e's 1.8 m leaves 1.35 m (eight or nine).
- **Two slots** through the arm take a zip tie up to 3.6 mm wide, one above the wrap and one below it.
- **To the Pi.** Down from the lower peg, under the idler's front edge, along under the front case, and up the
  case's outward end into the baffle. Under the case the cable can be tied through the twelve air slots in the
  floor.

## Print

PETG, the idler face on the bed, no supports. Every face stands at 45° or steeper. The pegs' undersides come to
a blunt point 3 mm wide for that.

## Not checked

- Nothing is printed.
- The power supply's support (Aldoale's, Printables 298752) stands beside the idler and is not in my model. The
  upper peg's ledge reaches 7 mm past the idler's side face, 40 mm in front of the idler and 84 mm above the
  extrusions' underside; the lower peg stays inside that face.
- How deep the thread in the end of the extrusion goes. The M8×50 goes no deeper than the M8×30 it replaces.
- How much the arm shakes with the bed. By a beam estimate it is stiffer than his (shorter and deeper at the
  root); that is not a measurement.

## Licence

GPL-3.0, as the rest of this repository's own work. It is drawn from scratch; only the hinge's dimensions are
taken from his arm.
