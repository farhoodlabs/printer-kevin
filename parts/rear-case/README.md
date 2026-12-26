# Rear electronics case, reworked for the SKR 2

A redraw of Squirrelbrain's rear case for the BTT SKR 2 on its own, once the Pi has moved to the front case
(`../front-case/`). First pass, 2026-12-25.
**The bottom was printed once, on 2026-12-26, in its earlier form: getting the nuts into it was obnoxious (the
owner), and its nut slots have been redrawn since ("Nut slots, after the first print", below). The bottom as it
is now, and the lid, are not printed. Everything else below was checked in the model only.**

| File | What it is |
|---|---|
| `kevin-rear-case-bottom.stl` | Bottom, as it prints (floor on the bed), 136 × 139.5 × 57 mm |
| `kevin-rear-case-top.stl` | Lid, already turned for printing (lid face on the bed), 136 × 139.5 × 30.8 mm |
| `build.py` | Source: `python build.py <out-dir>` (numpy, shapely, trimesh, manifold3d) |
| `preview.png` | Outside, lid, lid off, a section through the fan, both cases on the frame, exploded |
| `preview-riser-cutout.png` | The lid's cable cutout in the corner by the Z riser |
| `preview-y-motor-wire.png` | The notch for the Y motor's wire, at the rear wall's corner by the bed extrusion |
| `preview-fans.png` | The three 25 mm fans over the driver row, a section through one, and the lid's underside: fan seats, tie-down bridges, and the fans on with one harness |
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

**kevin's**, from the lid on the machine now: the cable cutout in the corner by the Z riser, drawn a quarter larger
(the owner, 2026-12-25). The cross-piece wall stops 115.5 mm from the bed extrusion and the baffle-end wall starts
18.75 mm from the cross piece, joined by a 10 mm concave quarter-round, open from the seam to the top of the lid.
On the lid it is 120 mm, 15 mm and 8 mm. The half-moon is a quarter larger than his as well: a 20 mm slot and a
10 mm half-round.

**New** (the owner, 2026-12-25: drivers closer to the vents, a forced-air intake, nothing gawky):

- **Board turned round.** The SKR 2 sits with its driver row along the rear wall, 30 mm in from the rear face, so
  the heatsinks are under the lid's rear edge. In the case fitted now the row is along the opposite wall, against
  the frame.
- **Vent slots over the whole driver row:** fifteen, 3 mm wide at 6 mm pitch, in the lid's rear chamfer.
- **Three 25 mm fans behind the slots, aimed at the drivers** (the owner, 2026-12-25). See Driver cooling, below.
- **A 40 mm fan in the lid.** A 40 × 40 × 10 mm fan (24 V, the one the lid has now) hangs under a honeycomb grille
  at the cross-piece edge of the lid, near the Z riser. With the three small fans blowing in at the rear, mount it
  blowing out.
- **No Pi opening.** The rear face is a plain 5 mm wall.
- **A way in for the Y motor's wire** (the owner, 2026-12-25). A round-topped notch, 8 mm wide and 8 mm tall, in
  the lower edge of the lid's rear wall, 9 to 17 mm from the bed extrusion, beside the Y motor. Lay the wire over
  the bottom's wall and the lid comes down over it. Inside, it runs along the rear wall behind the board's edge.

## Driver cooling

The lid's slotted chamfer is at 45° straight above the driver row, so a fan lying against it points at the
heatsinks. Three 25 × 25 × 10 mm fans hang there, inside the lid:

- Each sits on a 45° shelf across the corner between the rear wall and the lid. Behind the shelf is a closed box
  whose only other openings are five of the fifteen slots, so the fan draws outside air and nothing else.
- One fan is centred between the X and Y drivers, which run at 1.7 A. One is between Z and the extruder. The
  third is over the empty middle socket: it cools no driver, only the board under it. A box left without a fan is
  simply a vent.
- Nothing shows from outside. The lid lifts off with the fans on it.

Spacing, in the model:

| | |
|---|---|
| Fan outlet to the heatsinks, along the stream | 9 to 13 mm |
| Where the middle of the stream lands | 2.5 mm below the heatsink tops, on their centre line |
| Width of the stream at the heatsink tops | 32 mm front to back; the heatsink is 8.5 mm and the stepstick 20 mm |
| Each of the X, Y, Z and extruder heatsinks | 57% of its length is straight behind a fan's opening, the rest beside it. The fan's hub is over the gap between the pair, as on the clip |
| Closest a fan comes to a heatsink | 8.0 mm |
| Closest to a stepstick | 11.6 mm |
| Closest to a motor plug | 10.9 mm, for the wires to turn under |
| Fan's lowest corner | 2.7 mm above the seam, 2.6 mm behind the board's edge |
| Slots straight in front of each fan's opening | 34 to 42% of the opening; the rest of its air comes round inside the box |

The heatsink tops are taken as 23.6 mm above the board: an 8.5 mm socket, a 2.5 mm pin strip, a 1.6 mm stepstick
board and the 11 mm heatsink. Those are the usual sizes, not measured on kevin; the fans clear by enough that a few
millimetres either way do not matter. Until this change the model had them at 20 mm.

The heatsink clip in `../skr2-driver-fan-clip/` does not fit under this lid and is not needed with it.

### Wiring

All four fans, the three 25 mm ones and the 40 mm one, are wired together to the board's electronics fan output
(FAN0, `controller_fan` in the config, already at full power), the owner's choice (2026-12-25). So the harness
stays in the lid and the lid comes off with one plug.

Five tie-down bridges under the lid hold it: two between the 25 mm fans and three leading from the X/Y fan to the
40 mm fan. Each is a bar on two feet. Lay the wires along the bar and pass a zip tie through the gap under it
(4.6 × 2.2 mm, for ties up to 3.6 mm wide). The line between the fans is 7 mm in front of their top edges, and a
5 mm bundle on it hangs 5 mm clear of their air stream.

Before this the lid's 40 mm fan was the only moving air: first drawn directly over the X and Y drivers, then moved
to the Z-riser edge at the owner's direction, which left nothing blowing on the drivers.

## Board

BTT's SKR 2 size drawing: 109.67 × 84.30 mm, holes 101.85 × 76.30 mm. Four posts 5 mm tall with M3 nut slots.
Socket positions (X, Y, empty, Z, extruder from the board's left) are scaled from BTT's drawing, about ±0.5 mm,
and only place the slots. Seen from above with the rear wall at the top, the board's left edge (power and heater
terminals) is toward the baffle end, 9 mm from that wall.

## Hardware

- 3 × M5 screws, about 10 mm, and T-nuts (cross piece at 41 mm; bed extrusion at 23 and 93 mm; lower slots).
- Lid: 3 × M3×10 countersunk screws, 1 × M3×40 cap screw (the split block at the baffle end, head flush in the
  lid) and 4 × M3 hex nuts.
- Board: 4 × M3×6 or ×8 and hex nuts. All four nuts slide in from the cross-piece side, along the case's floor.
  Put them in before the board goes on.
- 40 mm fan: 4 × M3×16 countersunk from above through the grille corners and the fan, hex nuts underneath.
- 25 mm fans: up to three 24 V 2510 fans, each on 4 × M3×14 from the fan's side into M3 hex nuts. Slide each nut
  into its slot from the fan's opening before the fan goes on. Label side toward the drivers.
- 5 zip ties, 2.5 or 3.6 mm wide, for the fans' wiring.
- His `CASE_CABLE_PASSTHROUGH` baffle, 4 × M3x5x4 heat-set inserts, 4 × M3×8.

## Screws, looked at again (2026-12-25)

The owner asked whether each fastener is where it is for a reason that still holds. What changed:

- **Every nut pocket was turned 30°**, in the posts and on the fan shelves. A nut slides in on its flats, corner
  first. The pockets had a flat at the far end, so the nut stopped 0.3 mm short of the screw hole.
- **The two board posts by the rear wall** had their nut slots opening toward that wall, where its sloped foot
  leaves no room to push a nut in. They now open toward the cross piece, like the other two. The posts went from
  8 to 9 mm square, and the screw holes are 1.5 mm deeper so that an M3×8 no longer bottoms out.
- **The second lid post on the cross-piece side** moved 1.25 mm (112 to 110.75 mm) to clear the larger riser
  cutout, and the 40 mm fan moved 2 mm away from the cross piece for the same reason.
- **Lid screw posts.** Three were round posts, 8.5 and 9.5 mm across, with the nut slot cut most of the way through
  near the top (the owner: "almost no meat"). All four are now blocks 13 mm wide, with 3.6 mm of plastic either
  side of the nut and 4 mm above it: corbels on the full-height walls. At the baffle end, where the bottom's wall
  stops at the seam, the block is split at the seam (the owner): the lower half is on the bottom's wall with the
  nut in it, the upper half hangs from the lid, and one M3×40 goes through both. The board posts are now 10 mm
  square.

What stayed, and why: the three M5 positions are his and nothing is in their way; the two lid posts on the
cross-piece side stand in the gaps between the corner plate's bolt heads (70, 100, 130 mm); the other two hold
the rear corners.

## Nut slots, after the first print (2026-12-26)

The owner printed the bottom and found the hex nuts obnoxious to get in. In that print:

- the board's four slots started 0.5 mm above the floor with a square edge, so a nut pushed along the floor
  caught on the step;
- every slot was 2.6 or 2.7 mm tall for a 2.4 mm nut, under a bridged roof, with square edges all round.

Now, in all eight seats of the bottom:

- the board's slots have the case's floor as their floor: a nut pushed along the floor goes straight in;
- each slot is 3.0 mm tall. The screw pulls the nut up against the slot's roof, which is where it was;
- over its last 3 mm each slot opens out: 0.6 mm wider on each side and 1 mm taller (0.8 mm above and below on
  the lid's four, which have no floor to slide on);
- the hex seat on the screw's line is unchanged, so the nut still cannot turn.

[`tools/checks/rear_case_nuts.py`](../../tools/checks/rear_case_nuts.py) pushes a nut into each seat in the
model, and says of the printed bottom that its four board seats fail: the nut meets the step 3 mm out.
**Not printed in this form.** Whether it is now easy with real nuts is not known.

## Getting it on the frame, the lid off, and the baffle's screws (2026-12-26)

From [`tools/checks/case_on_frame.py`](../../tools/checks/case_on_frame.py), which tests both cases against the
frame's own hardware:

- **The bottom** slides on and off rearward, away from the cross piece, with every frame bolt in place.
- **The lid** lifts straight up once the cable baffle is out of its seat (its four screws out, the baffle pulled
  3.5 mm outward): its flange is keyed into the seat in both halves, as on his. The corner plate's upper bolt
  heads are in the owner's cable cutout and do not hold it.
- **The Y endstop switch**, in Squirrelbrain's model, stands over the lid's corner by the bed extrusion and
  stops the lid 4 mm up. kevin homes without it. Whether the switch is still on the machine is not known; if it
  is, it comes off first.
- **The baffle's two rear insert holes were closed at their inner ends.** The lid-screw block at the baffle end
  stands 1.5 mm in front of them and was drawn after they were cut, so an M3×8 through the baffle's flange
  bottomed out 1.5 mm early: one hole in the bottom, one in the lid. They are cut through the block's edge now.
  **The bottom printed on 2026-12-26 has the closed hole** (the lower one nearer the rear wall): use an M3×6
  there, or drill it 1.5 mm deeper.

## Print

PETG, no supports. The fan shelves and their boxes print as 45° overhangs, as the lid's chamfer already does.
The five tie-down bars are 4.6 mm bridges.

## To check before trusting it

- **Cooling in this case is unproven.** Once fitted, run the driver temperature test at 1.7 A (see the README at
  the top of this repository).
- **Heatsink height.** Measure board top to heatsink top on kevin; the model assumes 23.6 mm.
- **Fan holes.** The seats take M3 on a 20 mm pattern, as the clip does. Check the fans you fit.
- kevin's Y drag chain (Squirrelbrain's Y-axis chain on 6d6178's fixed frame mount, Printables 155232 and 445573)
  is not in his model, so how it reaches the half-moon has not been checked.
