# Rear electronics case, reworked for the SKR 2

> [!CAUTION]
> **PRINT HOLD — ALL PARTS. DO NOT PRINT.** Treat every design and variant as suspect.
> Extensive printability and hands-on assembly validation are outstanding. This overrides all
> earlier print advice, CAD checks, slicer results and reports of a part being fitted.
> [Individual holds and required tests](../README.md)

The four upright 2510 intakes sit on the **black base**. The rear grille rises above the
normal seam, so all 28 cells and eight nut seats stay in that one part. The **yellow lid** lifts
past the clipped upper corners. The two lids use the same [4010 exhaust mount](#lid-exhaust).

**[Print history](../README.md#case-print-history), 2026-12-28.** The bottom and the earlier lid
are printed. The current lid with the corrected bevel is **unprinted**. The owner is keeping
the earlier lid. Full assembly fit remains open.

**Y-chain access ([#66](https://git.farh.net/farhoodlabs/printer-kevin/issues/66), accepted).**
The [fixed foot](../y-chain/) extends over the lid to keep the footprint small.
Move the foot clear before lifting the lid straight up. The 0.049 mm overlap at rest
is a CAD measurement. No physical seating problem has been reported.

![Raised black panel and revised yellow 4010 lid in SolidCraft](preview-2510.png)

## Held files

| File | Orientation and purpose |
|---|---|
| **HOLD** [`kevin-rear-case-bottom.sc`](kevin-rear-case-bottom.sc) | SolidCraft source for the base and three samples |
| **HOLD** [`kevin-rear-case-top.sc`](kevin-rear-case-top.sc) | SolidCraft source for the lid, grille opening and 4010 mount |
| **HOLD** `kevin-rear-case-bottom.stl` | Floor down, 136 × 139.5 × 57 mm |
| **HOLD** `kevin-rear-case-top.stl` | Flat exterior down, 136 × 139.5 × 30.84 mm |
| **HOLD** `kevin-2510-pocket-sample.stl` | Second fan bay including both stops, floor down, 26 × 28.1 × 44.85 mm |
| **HOLD** `kevin-skr2-post-sample.stl` | One SKR 2 post, floor down, 28 × 16 × 9 mm |
| **HOLD** `kevin-rear-lid-nut-sample.stl` | Split post with its side slot, cut face down, 13 × 9.9 × 8.76 mm |

### Lid-nut seats in the rear bottom

**[HOLD #61](https://git.farh.net/farhoodlabs/printer-kevin/issues/61)**. Use four thin
M3 DIN 562 square nuts (5.5 × 5.5 × 1.8 mm) for the lid, plus four of the same size for the
SKR. The eight fan nuts in the rear face stay hex. The three M5 frame holes, lid screw axes,
lid screws and lid geometry are unchanged.

The [former hex seats](../../tools/checks/results/2026-12-27-rear-nut-roofs.svg) started
circular paths above empty slots. Each new side entry flares to 7.2 mm at the tall posts
and 6.7 mm at the split post. The 6 × 2.4 mm slot ends at a flat stop 2.85 mm beyond the
screw axis. The first roof layer leaves a 3.6 × 6 mm opening. The next narrows that to
3.6 × 3.6 mm before the Ø3.4 mm bore. Keep the first and regular layers at 0.20 mm for
this sequence. The revised slice spans the split slot on layers 125–126 and the three tall
slots on 265–266. The circular walls start on layers 127 and 267.

![Split post sliced with two straight bridge steps before the round bore](../../tools/checks/results/2026-12-27-rear-square-bridges.svg)

The [split-post sample](kevin-rear-lid-nut-sample.stl) comes from the base at X113.5–126.5,
Y124.55–134.5, Z20.4–29.16, lowered to the bed. The bridge steps are on layers 23 and 24.
Inspect both spans for sag. Slide a measured nut to the stop and check a straight M3 screw
starts by hand, draws the nut up without spinning, and backs out cleanly. Check the nut can
be withdrawn. The owner confirmed that the nut pocket fit in the printed split-post sample.
The sample omits the nearby fan divider and cannot establish assembled access.

## Driver cooling

Each fan frame sits on a continuous shelf. Five dividers form four 25.6 mm wide pockets.
The nominal frames have 0.3 mm play on either side. Two diagonal M3×16 socket heads per fan
enter from inside the empty case. The regular M3 hex nuts load straight into the rear face.
The pocket flats resist rotation. Hold the nuts in place until the screws start.

![Shelf, pocket dividers and diagonal screw bores from the board side](preview-2510-pockets.png)

![Four nominal fan frames and the eight screws from the board side](preview-fans.png)

The [printer assembly](../../cad/) links simplified frames, hubs and mounting hardware. It omits blades
and wires. Check the actual corner holes and orientation before relying on the model.

| Dimension | Trial value |
|---|---|
| Fan envelope | 25 × 25 × 10 mm with a 20 mm square screw pattern |
| Fan centres from bed extrusion | 29.85, 56.65, 83.45, 110.25 mm at Z30.2 |
| Shelf top and grille top | Z17.7 and Z44.85, with the case seam elsewhere at Z29.16 |
| Fan bores and rear nut seats | Ø3.4 and 5.95 mm across flats |
| Hardware model | M3×16 with Ø5.5 × 3 mm head, 5.5 mm across flats × 2.4 mm hex |
| Screw stack | 10 mm frame, 2.6 mm wall, 2.4 mm nut and 1 mm tip beyond the nut |
| Rear intake openings | Seven hexagonal cells per fan, 203 mm² geometric face area per bank |
| Driver heatsink tops | Estimated Z34.2, with 19.1 mm between the fan outlet and the nearest sink edge |

The upper bevel is solid. [#58](https://git.farh.net/farhoodlabs/printer-kevin/issues/58) documents
the previous angled fan cuts breaking through the roof. The black panel rises into a matching
opening with 0.4 mm nominal clearance at the top. The Y-motor lead exits beside it.
The four intakes stay in the base when the lid comes off. Keep fan leads clear of the rotor
and provide a disconnect for the lid exhaust. The old single-plug lid harness is superseded.
Check actual fan ratings, total output load and wiring before connecting the five fans.
The earlier 1.7 A test used a separate clip. Closed-case performance is open in
[#32](https://git.farh.net/farhoodlabs/printer-kevin/issues/32).

## Lid exhaust

The [rear bevel revision](https://git.farh.net/farhoodlabs/printer-kevin/issues/64) of 2026-12-28
removes a 0.43 mm step where the old vents were filled. The centre now follows both end faces
with a 3 mm wall throughout the 45° slope. The owner is keeping the existing lid. Inspect the
finish on the next lid made for normal use.

![Current SolidCraft rear lid with continuous bevel above the 2510 carrier opening](preview-lid-bevel.png)

![Rear lid on the left, front lid on the right, fitted with reference hardware](preview-hex-lids.png)

Both yellow lids use the rear panel's 7.2 × 6.3 mm hex spacing. Each grille has 19 open
cells with 551 mm² total face area. The four corner hexes hold the nuts. They are open
from above and do not count toward the vent area. The image uses dark hardware.

The rear centre stays 110 mm from the bed extrusion and 41.5 mm behind the cross piece.
The 42 mm wide land adds 4 mm inside the lid, lowering the fan to Z43–53. The outside stays
flat at Z60. The mount assumes a 40 × 40 × 10 mm frame with holes on a 32 mm square.

1. With the lid off, load four ordinary M3 nuts from the outside. The seats are 5.95 mm
   across flats and 4.4 mm deep for nominal 5.5 × 2.4 mm nuts. Hold them until engaged.
2. With air directed out through the lid, fit four M3×16 socket screws through the fan
   from inside. The tips sit 1 mm below the outside face and the nuts 2 mm below it.
   The hardware remains visible from directly above. Check the rotor and wire exit.
3. Check nut pickup, removal and the two bridge layers over each pocket. At 0.20 mm the
   straight spans run across the opening on layers 23 and 24 before the round Ø3.4 bore.
   [#59](https://git.farh.net/farhoodlabs/printer-kevin/issues/59) tracks bridge sag,
   first-layer spread, actual screw lengths and wiring.

## Board

The board moved 12 mm toward the cross piece. Its envelope runs from 24.7 to 109 mm
behind that face. The four mounting positions are 28.7 and 105 mm back, at 18.24 and
120.09 mm from the bed extrusion. The 13 mm feet still have 1.5 mm corner bevels and
a Ø6.8 × 1.2 mm raised washer including the 45° root. The board underside stays at Z9.
The model uses a 109.67 × 84.30 × 1.6 mm board on a 101.85 × 76.30 pattern.
The plugs have 9 mm to the fans and 6 mm to the nearest screw head in the model.
Check actual connectors, cable turns, tie points, access beside the corner bracket and
the single 24 V pair to the board under [#25](https://git.farh.net/farhoodlabs/printer-kevin/issues/25).
The Pi and buck converter stay in the front case.

## Hardware and proposed assembly order

1. Check the three M5 frame screws and T-nuts at the cross piece and bed extrusion.
   The nominal screws are about 10 mm long. Check the extra M6 head in the reference assembly.
2. Load four thin M3 DIN 562 square nuts for the lid **before fitting the fans**. Load the
   split post from the fan side. Check the nuts stay aligned until each screw engages.
3. Fit four 2510 fans with air directed toward the board. Verify the fan arrows and cable exit.
   Use eight regular M3 hex nuts and eight M3×16 socket heads, two per frame. Start from
   the board side with a short key while the board is out. Access with the board fitted is limited.
4. Load four thin DIN 562 M3 square nuts from the cross-piece side. Lower the board onto the
   rings and check all four M3×8 socket heads, wiring and terminal access.
5. Fit the [4010 exhaust](#lid-exhaust) by the riser with the socket heads inside.
   Check the lid lift with the cable baffle removed and the Y-chain foot clear. Use the
   existing three M3×10 countersunk lid screws and one M3×40 socket screw at the split post.
6. Check the external `CASE_CABLE_PASSTHROUGH` with four M3×5×4 heat sets and four M3×8 screws.
   The reference Y endstop and its mount can obstruct a straight lift. Kevin homes Y sensorlessly.

## Fan pocket sample

**HOLD.** This is the second pocket cut from the base with both dividers at full width.
For bench validation, check all seven cells for bridging, measure the frame seat, fit an
actual fan and load both hex nuts from behind. The mounting holes and fan frame must line up
without using the screws to force the frame into position. Check screw pickup, nut rotation,
wire exit, removal and rattling. A single bay cannot verify clearance to the SKR or lid.

## SKR 2 post sample

**HOLD.** [#31](https://git.farh.net/farhoodlabs/printer-kevin/issues/31) tracks insertion and
[#52](https://git.farh.net/farhoodlabs/printer-kevin/issues/52) tracks the square seats.
Check the [lid-nut seats](#lid-nut-seats-in-the-rear-bottom) separately.

![Raised washer and flared slot on the 28 × 16 mm floor sample](preview-skr-square.png)

The mouth flares to 7.2 mm and meets the floor without a step. The 6 × 2.4 mm seat ends at a flat
stop 2.85 mm past the screw axis. The block leaves 3.5 mm per side at the straight part of the slot.
The 1.4 mm roof has two 0.20 mm steps. The first bridges the slot on either side of the screw,
the second bridges across the narrower gap and the round Ø3.4 mm bore starts above them.
These steps depend on the layer height.

The suppressed SKR sample feature uses the outboard rear post at X105, Y120.09 in print
coordinates. It cuts out X84.3–112.3 and Y112–128. See the [geometry checks](../../tools/checks/skr_mounts.py).

OrcaSlicer 2.5.4 with Standard @Kevin, Inland PETG, 0.20 mm layers and supports off estimates
45 layers, 1.67 g and 6 min 22 s for the sample. The first two roof layers are 33 and 34.
The initial round opening started its circular perimeter over the slot. The revised slice
lays straight bridges first. Actual sag, handling and strength remain unverified.

### Physical checks before applying this shape elsewhere

1. Inspect the underside of both bridges. With the floor level, slide a measured thin square
   nut in from the long clear side. Check for catches and whether it moves when the case is tipped.
   There is no retaining lip. Check that the nut aligns at the stop and can be removed.
2. Use a 1.6 mm spacer with a clearance hole to represent the PCB. Start an M3×8 by hand with
   the nut resting on the floor. Check that the nut lifts and clamps without spinning or hitting
   the blind bottom. The modeled tip is at Z2.6, 1.1 mm above the bottom of the bore.
3. Before accepting the complete base, check the board's actual thickness and components
   underneath, all four screw heads, the rear corner near the lid post and access with wiring.
   The sample cannot establish whole-board fit or long-term clamp load.

## Print assumptions under review

The corrected lid was sliced exterior down in Bambu Studio 02.09.02.65 with a 0.4 mm nozzle,
0.20 mm Standard, Generic PETG, textured PEI and supports off. Both profiles show a straight
outer wall across the former vents on layers 1–63. See the [toolpath comparison](../../tools/checks/results/2026-12-28-rear-bevel.txt).

| Revised lid | Layers | Material | Estimated time |
|---|---:|---:|---:|
| A1 mini | 154 | 60.73 g | 2 h 35 min 11 s |
| P1S | 154 | 60.71 g | 2 h 02 min 56 s |

Earlier base and sample estimates used OrcaSlicer 2.5.4, Standard @Kevin, Inland PETG,
0.20 mm layers and supports off.

| Held item | Layers | Material | Time |
|---|---:|---:|---:|
| One fan pocket | 224 | 5.76 g | 25 min |
| SKR 2 post | 45 | 1.67 g | 6 min 22 s |
| Split lid post | 44 | 0.87 g | 4 min 42 s |
| Base | 285 | 97.18 g | 3 h 56 min 47 s |

## Regenerate and check

Edit the native SolidCraft files. Leave all three sample features suppressed. The exporter enables
them separately in a temporary session. The scripts also produce simplified component envelopes.
Run with `solidcraft-cli`, numpy, trimesh and manifold3d from the repository root.

```sh
python tools/verify.py out
python tools/checks/lid_fans.py out/front-case-build out/rear-case-build
python tools/checks/rear_case_fans.py out/rear-case-build
python tools/checks/skr_mounts.py out/rear-case-build
```

See the [geometry log](../../tools/checks/results/2026-12-28-rear-case-fans.txt) and
[assembly limits](../../tools/checks/README.md#skr-2-sample-and-assembly). The baffle fit,
cross-piece hardware, wiring, print strength and cooling still require physical checks.

## Attribution

A remix of Squirrelbrain's [RatRig V-Minion Electronics Enclosure](https://www.printables.com/model/303376-ratrig-v-minion-electronics-enclosure)
under [CC BY-NC-SA 4.0](LICENSE). Its external baffle stays separate. The frame interface, corner
reliefs and baffle seat follow the original. Kevin retains the enlarged bed cable opening and
Z-riser cutout. The fan carrier, grille, new seam and SKR 2 supports are local changes.
