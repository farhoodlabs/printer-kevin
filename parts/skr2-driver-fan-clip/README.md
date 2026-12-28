# SKR 2 driver fan clip

> [!CAUTION]
> **PRINT HOLD — ALL PARTS. DO NOT PRINT.** Treat every design and variant as suspect.
> Extensive printability and hands-on assembly validation are outstanding. This overrides all
> earlier print advice, CAD checks, slicer results and reports of a part being fitted.
> [Individual holds and required tests](../README.md)

Holds a 25 × 25 × 10 mm fan over the X and Y stepper drivers on a BTT SKR 2 (sockets 1 and 2). It presses onto
the two heatsinks and stays there by friction: no screws into the board or the case, and it lifts straight off.
Drawn 2026-12-25. Original to this repository, GPL-3.0.

| File | What it is | State |
|---|---|---|
| **HOLD** `skr2-fan-clip.stl` | The clip: a flat plate with the fan on top, 3 mm above the heatsinks | HOLD, previously printed |
| **HOLD** `skr2-fan-duct.stl` | The same grip with a duct: two funnels, one onto each heatsink, split under the fan's hub | HOLD, previously printed |
| `clip.py`, `duct.py` | Sources: `python clip.py <out-dir>` (numpy, trimesh, manifold3d) | |
| `preview-clip.png`, `preview-duct.png` | Each part, alone and on the heatsinks | |

## Why

kevin's X and Y motors run at 1.7 A on TMC2209s. Without moving air the Y driver reached its 150°C shutdown while
holding still. With one of these on the heatsinks and a 24 V 2510 fan on the board's FAN0 output, neither driver
raised its 120°C warning through a resonance sweep and a ten-minute hold at full current (2026-12-25). That test
ran with an earlier print; which of the two it was is not recorded, and the two have not been compared.

## Assumed fit

- Heatsinks 9 mm along the driver row (the fins run that way), 8.5 mm across it, 11 mm tall, as measured on
  kevin's. The walls are set at exactly 8.5 mm.
- Socket spacing 21.7 mm, scaled from BTT's drawing. The pockets have 0.5 mm of play along the row, so an error of
  ±0.4 mm is allowed in CAD only.
- The grip: two flat walls slide 5 mm down each heatsink's flat sides. The open ends of the fins, where the air
  comes out, are left clear.
- Fan holes 20 mm apart. Verify the real fan pattern.

## Hardware

- Clip: 4 × M3×14 through the fan into M3 hex nuts in pockets under the plate.
- Duct: the nuts slide into slots inside the plate from its front and back edges, 1.2 mm below the fan, so the
  plate is clamped between fan and nut. 4 × M3×14 from above.

## Print assumptions under review

Unvalidated assumptions include PETG, fan face on the bed, no supports. Both files are already turned that way.

The [rear case trial](../rear-case/#driver-cooling) uses four upright 2510s in the black base.
The earlier clip test does not establish the cooling performance of that layout.
