# Camera arm on the Y idler

An arm that holds a webcam in front of the bed from the two M8 bolts in the front face of the Y idler. It is
optional: the front case and the screen do not need it. Drawn 2026-12-26. **Unprinted.** Checked in the model only.

Later the same day the power supply's front cap got an arm of its own
([`../psu-mount/`](../psu-mount/), `kevin-psu-cap-camera-arm.stl`, on two screws in the cap's face), which the
owner asked for as the more seamless way. This arm stays as the other way to hold the camera: bolted to the
frame, and 12 mm from the bed's centre line where that one is 69 mm. Use one or the other.

| File | What |
|---|---|
| `kevin-camera-arm.stl` | The arm, as it prints (the face that sits on the idler on the bed), 34.3 × 106 × 80 mm, about 58 g |
| `preview.png` | On the machine with a C920, from the side, from the front, the cable's way to the Pi, as it prints |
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
| Pivot in front of the idler's face | 73 mm | 63 mm |
| Pivot above the bed's surface | 6 mm | 7 mm |
| Pivot from the bed's centre line | 12 mm, toward the power supply | 52 mm, toward the front case |

The 12 mm keeps a C920's body, 94 mm wide, 4 mm short of the screen's picture.

A C920 upright on the adapter, or leaning up to 30° toward the bed, stays clear of the bed through its whole
travel and of anything printed on it. At 45° its body reaches into the space a print at the bed's front edge can
fill, and the adapter touches the arm. The arm itself passes 10.2 mm from the bed plate at firmware Y 185, and
15.7 mm from a print.

**The pivot went 15 mm forward on 2026-12-26** (the owner: "yes move the pivot the 15mm, if i hate it i'll take
the camera off"). The arm had been placed for a bed whose front edge stops 143 mm forward of the cross piece; it
goes to 157.4 mm (issue #30; `docs/frame-geometry.md`, "The bed's travel"). With the pivot 58 mm in front of the
idler the arm was 5.0 mm from the bed plate and a C920 was clear only to 15°.

## The cable

- **Two slots** through the arm take a zip tie up to 3.6 mm wide, one near the hinge and one at the base. The
  cable runs down the side of the arm away from the screen.
- **To the Pi.** Down past the base, under the idler's front edge, along under the front case, and up the case's
  outward end into the baffle: about 0.45 m by my tally. Under the case the cable can be tied through the twelve
  air slots in the floor.
- **Spare cable.** There is no place for it on the arm. Until later on 2026-12-26 the arm had two pegs on its
  side to wrap it round; the owner dropped them ("ugly"). A C920's cable is 1.5 m, so about a metre is left over.

## Print

PETG, the idler face on the bed, no supports. Every face stands at 45° or steeper.

## Not checked

- Nothing is printed.
- The power supply's support (Aldoale's, Printables 298752) stands beside the idler and is not in my model. The
  arm stays 13.6 mm inside the idler's side face on that side. The cap of `../psu-mount/` stands 15 mm from the
  idler and no higher than it, under a C920 on this arm.
- How deep the thread in the end of the extrusion goes. The M8×50 goes no deeper than the M8×30 it replaces.
- How much the arm shakes with the bed. By a beam estimate it is stiffer than his (shorter and deeper at the
  root); that is not a measurement.

## Licence

GPL-3.0, as the rest of this repository's own work. It is drawn from scratch; only the hinge's dimensions are
taken from his arm.
