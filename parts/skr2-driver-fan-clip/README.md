# SKR 2 driver fan clip

Holds a 25 × 25 × 10 mm fan over the X and Y stepper drivers on a BTT SKR 2 (sockets 1 and 2). It presses onto
the two heatsinks and stays there by friction: no screws into the board or the case, and it lifts straight off.
Drawn 2026-12-25. Original to this repository, GPL-3.0.

| File | What it is | State |
|---|---|---|
| `skr2-fan-clip.stl` | The clip: a flat plate with the fan on top, 3 mm above the heatsinks | Printed |
| `skr2-fan-duct.stl` | The same grip with a duct: two funnels, one onto each heatsink, split under the fan's hub | Printed |
| `clip.py`, `duct.py` | Sources: `python clip.py <out-dir>` (numpy, trimesh, manifold3d) | |
| `preview-clip.png`, `preview-duct.png` | Each part, alone and on the heatsinks | |

## Why

kevin's X and Y motors run at 1.7 A on TMC2209s. Without moving air the Y driver reached its 150°C shutdown while
holding still. With one of these on the heatsinks and a 24 V 2510 fan on the board's FAN0 output, neither driver
raised its 120°C warning through a resonance sweep and a ten-minute hold at full current (2026-12-25). That test
ran with an earlier print; which of the two it was is not recorded, and the two have not been compared.

## What it fits

- Heatsinks 9 mm along the driver row (the fins run that way), 8.5 mm across it, 11 mm tall, as measured on
  kevin's. The walls are set at exactly 8.5 mm.
- Socket spacing 21.7 mm, scaled from BTT's drawing. The pockets have 0.5 mm of play along the row, so an error of
  ±0.4 mm still fits.
- The grip: two flat walls slide 5 mm down each heatsink's flat sides. The open ends of the fins, where the air
  comes out, are left clear.
- Fan holes 20 mm apart. Check the fan before printing.

## Hardware

- Clip: 4 × M3×14 through the fan into M3 hex nuts in pockets under the plate.
- Duct: the nuts slide into slots inside the plate from its front and back edges, 1.2 mm below the fan, so the
  plate is clamped between fan and nut. 4 × M3×14 from above.

## Print

PETG, fan face on the bed, no supports. Both files are already turned that way.

The reworked rear case in `../rear-case/` cools the drivers a different way: three 25 mm fans inside its lid,
behind the vent slots, aimed at the driver row. This clip does not fit under that lid and is not needed with it.
