# The frame, measured

For drawing parts that bolt to a V-Minion built with Squirrelbrain's mods. Everything here was read from his full
machine model, "RatRig_V-Minion with SB Mods 301223.step"
([Printables 310673](https://www.printables.com/model/310673-ratrig_v-minion-with-sb-mods)), which has his Z
Drive V2 and the Z and X drag chains, as kevin does. `tools/stepbox.py` reads the position and corner points of
every part in a STEP assembly without a CAD kernel; that is how these were taken.

Not in that model, so not covered: kevin's Y drag chain (Squirrelbrain's Y-axis chain on 6d6178's fixed frame
mount, Printables 155232 and 445573) and its spool holder (DJ_Designs' front-mounted one, Printables 548546).

## The three extrusions

All 3060, 30 mm wide and 60 mm tall, undersides level.

| Extrusion | Length | Where |
|---|---|---|
| Bed extrusion | 270 mm | Front to back. The Y idler caps its front end, the Y motor cage its rear end |
| Cross piece | 115 mm | Joins the bed extrusion's side at right angles, 100 mm back from the bed extrusion's front end |
| Column | 345 mm tall | Stands in line with the cross piece, at its outer end |

Slot centres are 15 and 45 mm above the underside.

## The two corners beside the cross piece

The corner behind the cross piece is where Squirrelbrain's electronics case sits. The corner in front of it is
its mirror image, apart from what caps the bed extrusion. Distances are from the bed extrusion's side face
outward (along the cross piece) and from the cross piece's face (forward for the front corner, rearward for the
rear corner).

| Part | Outward | Along the bed extrusion | Height | Note |
|---|---|---|---|---|
| Cast corner bracket | 0 to 35.5 | 0 to 35.5 | 30.7 to 59.2 | Upper slot only. Legs 7.5 thick at the tips. Both corners |
| Corner plate, 3 mm | 55 to 145 | on the cross piece and column face | 0 to 90 | Both faces. M6 heads at 70, 100 and 130 (lower slot) and 130 (upper), standing 9 off the face |
| Side leg | 145 to 192.5 | from behind the cross piece to 30 in front of it | 0 to 20 | Under the column |
| Joining plate | to 60 | to 30 | 4 thick, under the extrusions | |
| Y idler (front corner) | 5 proud of the bed extrusion | from 80 to 128 | 0 to 66.5 | Its two M6 heads stand 11 proud, at 90, in both slots |
| Y motor (rear corner) | 10 proud | from 140 | 33 to 80 | The cage itself is flush with the bed extrusion |
| Y endstop mount (rear corner) | to 20 | 127 to 139 | above 50 | On top of the bed extrusion |
| Z drive (rear corner) | from 141 | 0 to 75 | 20 to 94 | 1.5 mm beyond the end of Squirrelbrain's case |
| Z motor (rear corner) | from 158 | 44 to 98 | 40 to 107 | |

## Above the corners

- The bed plate overhangs the bed extrusion by 77.5 mm on each side, 92.8 mm above the extrusions' underside:
  32.8 mm over a 60 mm tall case.
- The Y carriage reaches 1.5 mm past the bed extrusion's side, from 64 mm up: 4 mm over a 60 mm case.
- The bed's mounting hardware comes down to 67.8 mm, 23 mm out from the bed extrusion (a bed screw; its nut to
  70.2 mm), and to 72.1 mm at 12 mm out (two M3 heads). See "The bed's travel".

## The bed's travel

Read from the same model on 2026-12-26 (issue #30) and written out as solids in
[`tools/checks/travel.py`](../tools/checks/travel.py), which every check now uses.
`tools/checks/travel_from_step.py` reads the numbers again from the model and compares them.

| Moving part | Outward (X) | Along (Y), as drawn | Height | Note |
|---|---|---|---|---|
| Bed plate with its sheet | -106.5 to 77.5 | -99 to 85 | 92.8 to 98.2 | 184 mm square. The printed area is 180, 2 mm in from each edge |
| Carriage plate | -57 to 28 | -49.5 to 35.5 | 76 to 80 | Not a rectangle: three 5 mm rounds about the bed's screws, joined. Over the front-case side it is a point |
| Bed screws, M4 × 30, three | 23, -52, -52 | -7, 30.5, -44.5 | 67.8 to 97.8 | Nuts under the plate, 70.2 to 75.2. The one at 23 is the lowest thing over the cases |
| Two M3 heads under the plate | 11.8 | -12.6 and -1.5 | from 72.1 | |
| Carriage block, MGN15H | -30.5 to 1.5 | -36.4 to 22.4 | 64 to 76 | On a 250 mm rail from Y -155 to 95 |
| Belt mount and tensioner | -58.5 to -30.5; clamp screws to -61.5 | -34.5 to 24.5; tensioner screw to 29.5 | 54 to 76 | On the power supply side |

"As drawn" is where his model has the bed. For a firmware Y, **add Y − 112.6 to every figure in the Y column**:

- The block is 58.8 mm long on a 250 mm rail: 191.2 mm of travel. kevin's Y range is -6 to 185: 191 mm. So the
  range is the rail. At Y -6 the block's rear end is at the rail's rear end, where his Y endstop is.
- The nozzle is at Y -29.9 in his model. That puts it 2.3 mm inside the bed plate's front edge at firmware Y 0;
  2.0 mm would be exact for a 180 mm area on a 184 mm plate. The two agree to 0.3 mm.
- At Y 185 the bed plate's front edge is **157.4 mm** forward of the cross piece, 29.4 mm past the idler's face.
  The carriage plate's front is at 107.9, and the bed screw nearest the front case at X 23, Y 65.4.
- At Y -6 the bed plate's rear edge is at -217.6.
- Forward of Y 185 his model has 1 mm before the belt tensioner's body meets the idler, and its screw is drawn
  touching at Y 184: the firmware's limit is the mechanical one.
- **None of this was measured on kevin.** A Y endstop a millimetre off moves every figure by a millimetre.

**The idler is not a box.** It is 66.5 mm tall only from Y 100 forward, and from 105 at the height of the
carriage block. Behind that it is no higher than the bed extrusion, and the block runs over it. Until 2026-12-26
these notes and every check stopped the block at the idler's rear face, Y 80, which put the bed's front edge at
142.6 at most: **14.8 mm short**. The nozzle's line was then worked back from that as Y -39.

## Squirrelbrain's rear case, as it sits

139.5 mm along the cross piece (the cable baffle's rim included), 136 mm rearward from it, 60 mm tall, split at
29.16 mm.

- The wall opposite the Pi is against the cross piece's rear face, set 4 mm off it from 50 mm outward for the
  corner plate, with holes over that plate's bolt heads.
- One end is against the bed extrusion.
- The Pi wall faces the back of the printer; the vent slots are in the lid's chamfer above it.
- The cable baffle faces outward, in line with the Pi's USB sockets.
- Three M5 screws into T-nuts hold it, all in the lower slots: one into the cross piece 41 mm out, two into the
  bed extrusion 23 and 93 mm back.
- Above the seam the lid steps round the cast corner bracket; below it the corner is square.
- A 16 mm slot in the lid's cross-piece wall, 47.5 to 63.5 mm out, with an 8 mm half-round notched into the lid,
  lets the bed's cables in.

In his model a bolt head sits on the cross piece's rear face 33 mm out, in the lower slot, where his own case
bottom is. It is taken to be a leftover in the model.
