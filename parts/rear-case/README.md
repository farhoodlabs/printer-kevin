# Rear electronics case, reworked for the SKR 2

A redraw of Squirrelbrain's rear case for the BTT SKR 2 on its own, once the Pi has moved to the front case
(`../front-case/`). First pass, 2026-12-25.
**Not printed or fitted: everything below was checked in the model only.**

| File | What it is |
|---|---|
| `kevin-rear-case-bottom.stl` | Bottom, as it prints (floor on the bed), 136 × 139.5 × 57 mm |
| `kevin-rear-case-top.stl` | Lid, already turned for printing (lid face on the bed), 136 × 139.5 × 30.8 mm |
| `build.py` | Source: `python build.py <out-dir>` (numpy, shapely, trimesh, manifold3d) |
| `preview.png` | Outside, lid, lid off, a section through the fan, both cases on the frame, exploded |
| `preview-riser-cutout.png` | The lid's cable cutout in the corner by the Z riser. Drawn before the fan moved: the grille and slots in it are the earlier layout |
| `preview-cooling.png` | The heatsink clip and its 25 mm fan on the X and Y drivers under this lid, a section through them, and the lid |
| `LICENSE` | CC BY-NC-SA 4.0 |

A remix of Squirrelbrain's **RatRig V-Minion Electronics Enclosure**
(https://www.printables.com/model/303376-ratrig-v-minion-electronics-enclosure), licence **CC BY-NC-SA 4.0**, so
this folder carries that licence. Nothing of his mesh is copied; his parts were measured and redrawn. His
`CASE_CABLE_PASSTHROUGH` baffle is not included: get it from his page.

## What is his, what is kevin's, what is new

**His**, measured from his parts and his full machine model (`docs/frame-geometry.md`): the outside
(139.5 × 136 × 60 mm, seam at 29.16 mm, every bevel), the three M5 positions and the clearance holes over the
corner plate's bolt heads, the lid's step round the cast corner bracket, the half-moon cable opening for the bed's
cables, and the cable baffle seat on heat-set inserts. The space round the case is fixed: the Z drive stands
1.5 mm beyond the baffle end, and the Y motor and endstop are behind the rear face.

**kevin's**, from the lid on the machine now: the cable cutout in the corner by the Z riser. The cross-piece wall
stops 120 mm from the bed extrusion and the baffle-end wall starts 15 mm from the cross piece, joined by an 8 mm
concave quarter-round, open from the seam to the top of the lid.

**New** (the owner, 2026-12-25: drivers closer to the vents, a forced-air intake, nothing gawky):

- **Board turned round.** The SKR 2 sits with its driver row along the rear wall, 30 mm in from the rear face, so
  the heatsinks are under the lid's rear edge. In the case fitted now the row is along the opposite wall, against
  the frame.
- **Vent slots over the whole driver row:** fifteen, 3 mm wide at 6 mm pitch, in the lid's rear chamfer.
- **Intake fan in the lid.** A 40 × 40 × 10 mm fan (24 V, the one the lid has now) hangs under a honeycomb grille
  at the cross-piece edge of the lid, near the Z riser. It blows in over the board's power and heater terminals;
  the air crosses the board to the driver row and leaves through the slots above it.
- **No Pi opening.** The rear face is a plain 5 mm wall.

## Driver cooling

Nothing in this case blows directly onto the drivers. Two things cool them:

- **The heatsink clip** in `../skr2-driver-fan-clip/`, with its 25 mm fan, on the X and Y drivers, which run at
  1.7 A. The temperature test passed with one of that folder's two prints on the drivers. Both fit under this
  lid: 9.4 mm between the fan and the lid with the plain clip, 3.4 mm with the ducted one. The slots are straight
  above it.
- **Through-flow from the lid fan:** outside air in by the Z riser, across the board, out through the slots over
  the driver row. On its own this is unproven. The half-moon and the riser cutout are both beside the fan, so
  some of the air leaves there without crossing the board.

The lid fan was first drawn directly over the X and Y drivers, blowing down onto their heatsinks from 16 mm, with
no clip. It was moved to the Z-riser edge at the owner's direction (2026-12-25). Turning the fan over makes it an
exhaust that pulls outside air in through the slots, straight onto the driver row; nothing in the case has to
change for that.

## Board

BTT's SKR 2 size drawing: 109.67 × 84.30 mm, holes 101.85 × 76.30 mm. Four posts 5 mm tall with M3 nut slots.
Socket positions (X, Y, empty, Z, extruder from the board's left) are scaled from BTT's drawing, about ±0.5 mm,
and only place the slots. Seen from above with the rear wall at the top, the board's left edge (power and heater
terminals) is toward the baffle end, 9 mm from that wall.

## Hardware

- 3 × M5 screws, about 10 mm, and T-nuts (cross piece at 41 mm; bed extrusion at 23 and 93 mm; lower slots).
- 4 × M3×10 countersunk screws and M3 hex nuts for the lid; 4 × M3×8 and hex nuts for the board.
- Fan: 4 × M3×16 countersunk from above through the grille corners and the fan, hex nuts underneath.
- His `CASE_CABLE_PASSTHROUGH` baffle, 4 × M3x5x4 heat-set inserts, 4 × M3×8.

## Print

PETG, no supports.

## To check before trusting it

- **Cooling in this case is unproven.** Once fitted, run the driver temperature test at 1.7 A (see the README at
  the top of this repository) with the clip on. Leave the clip off only if the test also passes without it.
- kevin's Y drag chain (Squirrelbrain's Y-axis chain on 6d6178's fixed frame mount, Printables 155232 and 445573)
  is not in his model, so how it reaches the half-moon has not been checked.
