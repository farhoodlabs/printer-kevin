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

The [travel check](../tools/checks/results/2026-12-28-y-chain.txt) keeps the moving bracket
39.21 mm from either PSU arm at closest approach. Ten links from the STEP cannot span the
estimated rear limit with the last link straight. Actual count, travel datum and cable route
remain open. The belt below has a separate path.

## The three extrusions

All 3060, 30 mm wide and 60 mm tall, undersides level.

| Extrusion | Length | Where |
|---|---|---|
| Bed extrusion | 270 mm | Front to back. The Y idler caps its front end, the Y motor cage its rear end |
| Cross piece | 115 mm | Joins the bed extrusion's side at right angles, 100 mm back from the bed extrusion's front end |
| Column | 345 mm tall | Stands in line with the cross piece, at its outer end |

Slot centres are 15 and 45 mm above the underside.

### Y belt beside the PSU

The `Belt 650mm 9mm` body in the aligned assembly spans X −45.7 to −36.7 mm in the
bracket frame. Its lower run is 0.63 mm thick in the model. Relative to the bed
extrusion underside, the bottom of the run is Z51.775 at Y69.5 and Z51.842 at Y−114.5.
The two modeled Ø10 mm upper M6 heads reach Z50. See the [recorded gaps](../tools/checks/results/2026-12-27-psu-mount.txt).

Issue #26 stays open. The earlier check envelope starts at Z49.4, which overlaps both
heads by 0.6 mm vertically. Its original allowance is undocumented. The actual belt profile
and minimum gap during carriage travel have not been measured.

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
- The bed's mounting hardware comes down to about 72 mm within 15 mm of the bed extrusion.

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
