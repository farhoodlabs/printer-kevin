# The frame, measured

> [!CAUTION]
> **PRINT HOLD — ALL PARTS. DO NOT PRINT.** Treat every design and variant as suspect.
> Extensive printability and hands-on assembly validation are outstanding. This overrides all
> earlier print advice, CAD checks, slicer results and reports of a part being fitted.
> [Individual holds and required tests](../parts/README.md)

For drawing parts that bolt to a V-Minion built with Squirrelbrain's mods. Everything here was read from his full
machine model, "RatRig_V-Minion with SB Mods 301223.step"
([Printables 310673](https://www.printables.com/model/310673-ratrig_v-minion-with-sb-mods)), which has his Z
Drive V2 and the Z and X drag chains, as kevin does. `tools/stepbox.py` reads the position and corner points of
every part in a STEP assembly without a CAD kernel; that is how these were taken.

The source STEP omits the Y carrier and DJ_Designs' front spool holder (Printables 548546).
Kevin's SolidCraft assembly includes both as separate references.

## Y drag chain

The [three-hole assembly](../parts/y-chain/) uses the corrected 6d6178 foot, with its M6 axis at
X66.967, Y−14.976 on the crossmember top at Z59.951. The bed bracket seats under `sub_plate` at
Z75.951. Its M3 axes at X11.788, Y−12.627 and −1.447 are 11.180 mm apart in the saved pose.
These are aligned SolidCraft coordinates. The cases use a nominal Z60 top, leaving 0.049 mm
of overlap under the foot. The owner [accepted the obstruction to a straight lid lift](decisions.md#rear-lid-access-2026-12-28)
to keep the footprint small.

The [travel check](../tools/checks/results/2026-12-29-cad-y-chain.txt) keeps the moving bracket
39.21 mm from either PSU arm at closest approach. The 12-link carrier fits all 192 sampled positions with a straight last link.
The existing foot fits on Kevin. The actual home offset and loaded cable route remain open. The belt below has a separate path.

## The three extrusions

All 3060, 30 mm wide and 60 mm tall, undersides level.

| Extrusion | Length | Where |
|---|---|---|
| Bed extrusion | 270 mm | Front to back. The Y idler caps its front end, the Y motor cage its rear end |
| Cross piece | 115 mm | Joins the bed extrusion's side at right angles, 100 mm back from the bed extrusion's front end |
| Column | 345 mm tall | Stands in line with the cross piece, at its outer end |

Slot centres are 15 and 45 mm above the underside.

### Y belt beside the PSU

The owner confirms the **M5** arm screws clear the belt on the machine. The M6 on the
rear motor mount also clears. [#26](https://git.farh.net/farhoodlabs/printer-kevin/issues/26)
was closed as a false positive. An earlier test assumed an Ø10 mm head on each arm.

The [printed pair](../parts/README.md#psu-print-history) and the 50 mm revision share
four frame bores at Y69.5 and Y−114.5, Z15 and Z45, with 6 mm grip at X−36 to −30.
Comparing installed solids from `1ac7e01` and `6f120e7` within X−48 to −30, Y−155 to 100
and Z50 to 65.3 shows zero added material. The bevel removes 38.28 mm³ per arm.

The owner reports the lower belt at 50 mm above the underside of the 3060. The
[clearance check](../tools/checks/results/2026-12-28-psu-caps.txt) uses that height with
the CAD X span (−45.7 to −36.7) for a reference envelope. The exported 9 mm belt is
a separate CAD comparison. Neither gives an installed screw-head gap. The head shape,
lateral tracking and running clearances have no numerical measurements here.

### Heat sink trial

The revised arms leave **50 mm** between the PSU at X−80 and the 3060 at X−30.
Both thermal interfaces count toward this span. For example, two 0.25 mm layers of
[3M 8810](https://multimedia.3m.com/mws/media/122119O/3m-thermally-conductive-adhesive-transfer-tape-88xx-series-tds.pdf)
leave 49.5 mm nominal for the metal. A 50 mm wide part alone fills the gap. Check actual
bond line and sink dimensions before choosing the product. The installed CAD has no sink.

The [screening run](../tools/checks/results/2026-12-28-psu-caps.txt) covers the entire span
for 100 mm of length from Y−69 to Y31. Heights are relative to the underside of the 3060.

| Trial | Z range | Y belt | Moving hardware | Sensor wire envelope |
|---|---|---|---|---|
| Slotted fins, 20 mm | 5 to 25 | 25.00 | 29.00 | 8.01 |
| Continuous fins, 30 mm | 0.5 to 30.5 | 19.50 | 23.50 | 2.51 |

On the [20 mm part](https://m.media-amazon.com/images/I/41IF6tDzM7L.jpg) the two 100 × 20 mm
sides include slotted fins. The 3 mm base would sit at Z5 to 8 with the fins up. The
[30 mm candidate](https://m.media-amazon.com/images/I/51fK1+lS1XL._AC_SL1100_.jpg)
appears to have continuous side fins. The drawing gives conflicting length labels of 100 mm
and 3.74 inches. The private review model uses 100 mm, with a schematic fin section and
the solid web on top. This places the web against the broad middle land on the extrusion.
Fin orientation and heat transfer remain untested.

The 3060 side lands span Z2 to 10.9, 19.1 to 40.9 and 49.1 to 58. The lower T-slot interrupts
the contact area. The 30 mm trial overlaps about 2,030 mm² of flat extrusion face before
corner radii and tolerances. Check the real accelerometer cable and mount through travel.
Do not assign the [Mean Well reference plate rating](https://www.meanwell.com/Upload/PDF/UHP-350%28R%29/UHP-350-spec.pdf#page=6)
to this installation. Verify actual combined load and steady temperatures under #23.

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

In his model an M6 head sits on the cross piece's rear face 33 mm out, in the lower slot, where his own
case bottom is. Whether that screw is fitted on Kevin still needs checking.

## Kevin's rear case trial

The [revised rear case](../parts/rear-case/) keeps the outside envelope. The split rises from
29.16 to 44.85 mm at the black grille. The four 2510s stay with the base during lid removal.
The SKR 2 mounting rows now sit 28.7 and 105 mm behind the cross piece. See the
[M6 and baffle fit checks](../tools/checks/README.md#skr-2-sample-and-assembly).
