# Checks

The scripts behind every "checked in the model" in this repository, and what they printed on 2026-12-26. They
only take the volume common to two solids (`manifold3d`), so each runs in under a minute on one thread.
[`docs/decisions.md`](../../docs/decisions.md) says which decision rests on which.

Build the parts first; the checks read what the build scripts write:

```
python tools/verify.py out                 # rebuilds every part into out/<part>-build and compares with the committed STLs
```

| Script | Command, after `verify.py out` | Checks | Needs from outside |
|---|---|---|---|
| `travel.py` | imported by the others; `travel.py` alone prints its table | The bed, its carriage plate and block, every screw under the plate and the belt mount, as solids, and how a firmware Y places them. The one model of what moves (issue #30) | Nothing |
| `travel_from_step.py` | `travel_from_step.py occ.pkl` | Reads every number of `travel.py` again from Squirrelbrain's model, and moves his belt tensioner and carriage block against the idler to find the mechanical end of the travel. Exits non-zero if a number differs | `occ.pkl` |
| `carriage_sweep.py` | `carriage_sweep.py out [bezel-frame.stl]` | `travel.py` swept through firmware Y -6 to 185 against both cases, the screen's plate and LCD, the supply's brackets and stand-in: the nearest moving part to each, the gap, where, the same with 2 mm more travel, and the gap to a print. Exits non-zero if anything shares volume with what moves | Nothing. The screen's printed front frame is optional and reported as skipped without it. The stored result used `waveshare-4.3-dsi-v-minion-bezel-frame-colour1.stl`; the earlier drafts of the frame give other numbers for its row |
| `psu_mount.py` | `psu_mount.py out/psu-mount-build` | Brackets and supply against the frame, belt, carriage and bed; the 15 mm lane; the M6 heads and their tools; the four nuts for the supply (way in, seat, cannot turn) and how far each screw length reaches; the plate round the holes for his covers' screws; overhangs as printed | Nothing |
| `psu_real_supply.py` | `psu_real_supply.py out/psu-mount-build supply-stl-folder ["Front cover whit logo RatRig.stl" "Back cover.stl" "IEC support.stl" "Side door whit logo RatRig.stl"]` | The brackets and Aldoale's covers against Mean Well's own model of the supply: what of it leaves the 220 × 62 × 31 box, the base's thickness, its mounting notches against the brackets' screw lines, clashes, and where his covers touch it. Exits non-zero if a line that must be 0 is not | One STL per body of Mean Well's `UHP-350(201111).stp`, written out of the owner's CAD model in the case frame; Aldoale's four files |
| `psu_front_cover.py` | `psu_front_cover.py out/psu-mount-build "Front cover whit logo RatRig.stl"` | Aldoale's front cover on the new front bracket: clashes with the bracket, supply, idler, extrusion, belt and everything that moves; its screw holes against the plate's; the nuts shut in; which sides of the leads' space are shut and a bundle of leads out through its opening. Exits non-zero if a line that must be 0 is not | His file, Printables 298752 |
| `psu_back_cover.py` | `psu_back_cover.py out/psu-mount-build "Back cover.stl" "Side door whit logo RatRig.stl" ["IEC support.stl"]` | Aldoale's back cover, side door and IEC support (the plate for the mains inlet) on the new rear bracket | His files, Printables 298752 |
| `riser_camera_mount.py` | `riser_camera_mount.py out/riser-camera-mount-build [Body_x1.stl "[a]_Cover_x1 OV5640 Ratrig.stl" [spool_holder_front_mount.stl]]` | The camera mount on the Z riser: the part as printed, the plastic round every hole, its place on the riser against the corner plate, front case and Z cap, a spool at any height and DJ_Designs' holder, Biny's cover and tray turned 0° to 25° between the lugs and how far they turn free, the toolhead's parts and the bed, and the angles from the lens to the bed. Exits non-zero if a line that must be 0 is not | Biny's two files (Printables 763681) and DJ_Designs' holder (Printables 548546); without them the housing's outline as a prism and the holder as a box |
| `x_motor_cage.py` | `x_motor_cage.py out/x-motor-cage-9mm-build [his-zx-base.stl]` | Squirrelbrain's chain base on the 9 mm X motor cage: the base's tongue, its two M3×16, its two square nuts (way in, seat, cannot turn, lift or move), the plastic left round each nut slot, overhangs as printed. Exits non-zero on a fault | Nothing. His `ZX_BASE` exported from his machine model is optional and reported as skipped without it |
| `front_case_and_screen.py` | `front_case_and_screen.py out/front-case-build out/screen-mount-build bezel-frame.stl frame.pkl` | Case, lid, screen plate, LCD and Pi against each other and the frame; lid and screen removal; nut seats and ways in; plugs on the GPIO header; overhangs | The screen's printed front frame; `frame.pkl` |
| `case_on_frame.py` | `case_on_frame.py out/front-case-build out/rear-case-build out/screen-mount-build [his-case.model]` | Each bottom moved 6 mm from its place in the six directions, and the front bottom along its way on, against the corner plate and its bolt heads, the extrusions, the joining plate, the cast bracket, the side leg and the idler; each lid raised 45 mm against the same; the cable baffle seated and pulled out; its four screws in their holes. Exits non-zero if a lid is held by anything but the seated baffle or the front bottom's way on meets anything | Nothing for the frame. Squirrelbrain's case file for the baffle; without it that part is reported as skipped |
| `front_case_nuts.py` | `front_case_nuts.py out/front-case-build [older-assembled-bottom.stl]` | Pushes a nut into each of the bottom's fifteen seats (lid, screen, Pi, relay), along the floor for the relay's four; lifts it out; tries to turn it and pull it through once seated; measures each slot's depth and its mouth in the file; says which nuts lie under a board. Exits non-zero if a seat fails | Nothing. The optional second file is an older bottom to compare: `assembled-bottom.stl` from an older `build.py` |
| `rear_case_nuts.py` | `rear_case_nuts.py out/rear-case-build [older-build-frame-bottom.stl]` | Pushes an M3 nut into each of the bottom's eight seats, along the floor for the board's four, and tries to turn it once seated. Exits non-zero if a seat fails | Nothing. The optional second file is an older bottom to compare, built from an older `build.py` |
| `rear_case_fans.py` | `rear_case_fans.py out/rear-case-build` | The three lid fans against lid, bottom, board and drivers; lid removal; distances to heatsinks and plugs | The `rtree` package for the distance lines |
| `solidcraft_design.py` | `solidcraft_design.py cad/kevin-printer.sc [export-folder]` | The SolidCraft design file, read as the zip it is: every stored file against its hash; each top-level part, the file it came from and its placement; the design's text and every stored STEP header searched for home-folder paths, e-mail and network addresses; and, with the STLs `cad/export-stls.ts` writes, each export against its print file by volume and box sizes | Nothing; the exports for the last part |
| `frame_parts.py` | `frame_parts.py occ.pkl frame.pkl` | Makes `frame.pkl`: the frame parts round the two corners as convex hulls | `occ.pkl` |
| `frame_artefacts.py` | `frame_artefacts.py out/front-case-build frame.pkl occ.pkl his-case.model` | Whether the two non-zero frame lines of the front case check are clashes or artefacts of the frame model | `frame.pkl`, `occ.pkl`, Squirrelbrain's case file |

## The inputs, and where they are

- **`occ.pkl`** is what `tools/stepbox.py` writes from Squirrelbrain's machine model,
  "RatRig_V-Minion with SB Mods 301223.step" ([Printables 310673](https://www.printables.com/model/310673-ratrig_v-minion-with-sb-mods)):
  `python tools/stepbox.py that.step occ.pkl`. The same file is stored whole inside `cad/kevin-printer.sc` and
  can be taken out of it ([how](../../cad/README.md#the-file)). `frame_parts.py` gave 92 parts from it.
- **The screen's front frame** is `waveshare-4.3-dsi-v-minion-bezel-frame-colour1.stl`, the frame already printed
  for kevin's screen. It is not in this repository.
- **Squirrelbrain's case file**, for `frame_artefacts.py` and for the baffle in `case_on_frame.py`: `3D/3dmodel.model` unzipped from his
  `V-Minion_Case_1.0.3mf` ([Printables 303376](https://www.printables.com/model/303376-ratrig-v-minion-electronics-enclosure)).

`psu_mount.py` uses neither: its frame is a handful of boxes with the numbers of
[`docs/frame-geometry.md`](../../docs/frame-geometry.md), written out in the script. `travel.py`,
`carriage_sweep.py` and `case_on_frame.py` are written out the same way.

## Results

In [`results/`](results/), one file per script, as printed on 2026-12-26 from a fresh `verify.py` build with
Python 3.14.8, numpy 2.5.5, trimesh 5.2.6, manifold3d 4.0.0, shapely 2.2.0.

How to read them: a number after `x` is the volume two solids share, in mm³. `0.000` is no contact.

Lines that are not zero, and why:

- `psu-front-cover`: the two nut lines are meant to be more than 0 (his cover stands in front of the slots'
  mouths). "a 10 x 10 mm box through it x cover 0.318" is information, not a fault: his opening for the leads is
  about 9.7 mm tall at its narrowest, and the lines that must be 0 are the three for a 9 × 9 bundle.
- `psu-mount`: the nut lines marked
  "must be more than 0" are meant to be: they show the nut cannot turn, move or leave. M3×12 and M3×16 reach
  into the accelerometer's lane, which is why the README gives M3×8.
- `front-case-and-screen`:
  - the cross piece against the bottom (34.84) and the lid (5.56), and the cast corner against the lid (800.22).
    `frame_artefacts.py` tests both: the first is a film 0.024 mm thick from rounding the frame's position, the
    second is the convex hull standing in for the cast corner (Squirrelbrain's own lid shares 802.06 with the
    same hull in his own corner);
  - the Pi lifted straight up 30 mm (172.001): expected, it comes out by lifting 12, sliding 9, then lifting;
  - the Pi raised 12 mm with the screen on (3.124 against the plate): expected, the screen comes off first.
- `riser-camera-mount`: no line that must be 0 is not. The smallest distance it prints, 0.10 mm, is the gap at
  each end of Biny's cover between the lugs, his number. The line about Squirrelbrain's own spool arm is gone:
  kevin's holder is DJ_Designs', and the check now tests that one and a spool on it.
- `carriage-sweep`: no line is zero or "SHARES", inside the firmware's range or with 2 mm more travel. The
  closest pair is the supply's front bracket and the belt mount, 1.95 mm.
- `psu-back-cover`: the cover against the supply and the plate grown by 0.2 mm and more. It is a sliding fit;
  the line shows how close.
- `rear-case-fans`: stops after the overlap lines, for want of `rtree`.
- `case-on-frame`: the lines marked "expected" are meant: the baffle in its seat holds both lids, which is why
  it comes out first, and the Y endstop switch would hold the rear lid if kevin still has one. The front
  bottom meets something in every direction, and its way on with the idler's bolts left in meets them: that is
  why they come out. Its way on with them out shares nothing.
- `front-case-nuts`: "the same way with the Pi and relay fitted" is not zero for the relay's nuts and three of
  the Pi's: those lie under their boards and go in first. The second half is the bottom built from the script
  before the slots were redrawn; its four relay seats fail on purpose, a nut on the floor meets the post.
- `rear-case-nuts`: the second half is the bottom as printed on 2026-12-26, built from the script before the
  slots were redrawn. Its four board seats fail on purpose: that is the fault the redrawing removes.

These scripts check the designs as they are now. The scripts for designs that were replaced were not kept.
