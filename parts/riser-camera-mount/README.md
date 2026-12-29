# OV5640 camera mount on the Z riser

> [!CAUTION]
> **PRINT HOLD — ALL PARTS. DO NOT PRINT.** The owner selected black for the bracket.
> Completion is unconfirmed. The revised cover is unprinted.
> [Check the physical assembly](https://git.farh.net/farhoodlabs/printer-kevin/issues/54)
> before release. [All holds](../README.md)

[![Camera on Kevin with the spool removed](on-kevin.png)](../../cad/kevin-printer.sc)

[With the spool fitted](spool-on.png) · [Lens side](lens.png) · [Bracket alone](preview.png)

The black bracket follows the ends of the black housing. The recessed rail screws
sit inside the camera's height. A single 1.5 mm bevel follows both pivots and the
tapered sides. A through opening exposes the black riser between the screws.
The bracket is 95.4 mm tall, 27.3 mm shorter than the original strip.

![Mount, recessed screws and housing on the assembled riser](installed.png)

The [cover](lens.png) carries one [Farhood Labs F](https://git.farh.net/farhoodlabs/logos/src/branch/main/alternates/f-side/farhood-labs-f-mark-mono.svg)
below the lens. It reads upright with the cable at the bottom. The 10.5 mm mark
is recessed 0.4 mm into the black lens face. The original tray, opening and
pivot positions are unchanged. The assembly omits the camera board and lens.

## Design and hardware

| File | Purpose |
|---|---|
| **HOLD** [`kevin-riser-camera-mount.sc`](kevin-riser-camera-mount.sc) | Native SolidCraft source linked into [Kevin](../../cad/kevin-printer.sc) |
| **HOLD** [`kevin-riser-camera-mount.stl`](kevin-riser-camera-mount.stl) | Exported bracket, 95.4 × 34.8 × 16.6 mm, riser face down |
| **HOLD** [`kevin-ov5640-cover.sc`](kevin-ov5640-cover.sc) | Linked SolidCraft cover with the lens face marked as the print face |
| **HOLD** [`kevin-ov5640-cover.stl`](kevin-ov5640-cover.stl) | Cover, 82.5 × 15.8 × 13.86 mm, lens face down |
| [`build.py`](build.py) | Exports both linked parts in their print orientations |

The bracket and cover use a single black filament. The camera turns about a vertical axis
9 mm in front of the extrusion and 2 mm beyond the edge nearest the bed.
The lens is aimed 17° toward the bed in the model. The screws shown in the
assembly are ISO 4762 references. The wire, actual camera board, inserts and
T-nuts are absent.

| Joint | Hardware and dimensions |
|---|---|
| Z riser, slot nearer the bed | 2 × M6×12 into T-nuts, 60 mm apart vertically. Ø6.5 mm bores and Ø11.6 mm head recesses. The 4 mm floors leave 8 mm of screw beyond the bracket. |
| Camera pivots | 2 × M3×8 into the tray inserts, through Ø3.4 mm bores. Each Ø6.6 mm counterbore leaves 2.2 mm under the head. The 83 mm gap allows 0.25 mm each end around the nominal 82.5 mm cover. |
| Cable | Lay the wire into the 6.2 mm slot from the riser side. The slot narrows above 10.6 mm to a 2.8 mm roof. The plug stays outside the slot. |

![Lower pivot, screw head and open cable channel](cable-window.png)

## Fit check

1. Remove the spool. Its flange covers the M6 tool paths at the modeled height.
   Leave the holder on the other slot.
2. On the bench, check the real cover length, tray inserts and cable exit.
   Fit both M3 pivots and set the camera angle. At the modeled height a
   straight 50 mm key below the lower pivot intersects the front lid.
3. Lay the cable into the rear entry. Check its bend through the full working
   angle. The cable must stay clear of the two mating faces and the T-slot.
4. With both T-nuts in the bed-side slot, check the M6 screws for engagement
   and bottoming. Both screw heads are accessible with the camera installed.
   Check the LED diffuser, cable slack and bed travel before refitting the spool.
5. Refit the spool and check that it turns freely. Remove the spool and undo the
   M6 pair to service the camera on the bench.

## Verification

The [assembly check](../../tools/checks/results/2026-12-29-camera-cover-assembly.txt) uses
the installed housing, holder, screws and both print meshes. The modeled
minimum gap to the spool is 4.27 mm over a 0–25° sweep in 1° steps. This assumes a
flat flange starting 21.2 mm forward in the assembly. Spool runout, cable clearance,
insert grip, optical framing and the real moving envelope need hands-on checks.

The [cover review](../../tools/checks/results/2026-12-29-camera-cover.txt) compares
first-layer detail and bridge support in Bambu Studio. The [bracket review](../../tools/checks/results/2026-12-29-camera-revision.txt) records
the print hash, bridge spans and unverified features. The [earlier review](../../tools/checks/results/2026-12-29-camera-fit.txt)
applies only to the superseded strip with the closed cable window.

## Sources

The camera tray and the source for the modified cover come from Biny's
[OV5640 housing](https://www.printables.com/model/763681-webcam-mount-for-v-minion),
after Slidr's PanzerObserver. The [spool holder](https://www.printables.com/model/548546-v-minion-spool-holder-front-mounted)
is DJ_Designs' front mount. The original Kevin bracket and the revised bracket
are GPL-3.0. See the [CAD inventory](../../cad/) for the reference licences.
