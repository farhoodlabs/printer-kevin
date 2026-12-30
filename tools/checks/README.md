# Checks

> [!CAUTION]
> **Print hold except for the [six first-fit plates](../../parts/README.md).** Treat every design and variant as suspect.
> Extensive printability and hands-on assembly validation are outstanding. This overrides all
> earlier print advice, CAD checks, slicer results and reports of a part being fitted.
> [Individual holds and required tests](../../parts/README.md)

These scripts check the generated parts against each other and the frame. They measure shared volumes
with `manifold3d`. The PSU checks also test hole positions, print surfaces and tool paths.
[`docs/decisions.md`](../../docs/decisions.md) says which decision rests on which.

Check the hold labels with `python3 tools/print_hold.py`. It also matches the [case files](../../parts/README.md#case-print-history)
and [PSU arms, public caps and IEC panel](../../parts/README.md#psu-print-history) by SHA-256.
The audit flags projects with supports enabled, support overrides, enforcers,
paint or unverified settings. These block fit prints. Inspect the actual Bambu Studio
paths for stable starts and anchored bridges before recommending any print.
Both public caps include the recessed Farhood Labs F. A changed file
starts with no reported print. Print status has no effect on the hold. No CAD rebuild is needed.
A zero exit code checks the labels and the hashes of all six first-fit projects and their linked sources. The current rebuild
includes the Pi M3, flat floor, 24 V entry, SKR 2 and UHP square nut checks, plus the
four rear fan pockets and both 4010 lid mounts. Earlier front assembly logs predate
the Pi mounting change, relay removal and switch to one 24 V pair. No check approves printing.

For [#25](https://git.farh.net/farhoodlabs/printer-kevin/issues/25), `pi_mounts.py` and
`front_case_and_screen.py` use two Ø4.5 mm gauges through the front floor and over the tie-down
with a 9 mm trial centreline radius. `psu_mount.py` checks both cap exits with four straight
gauges in case the two 24 V pairs split at the supply. These are separate local checks.
Actual wire diameter, bend limits, terminals, strain relief and the full routes remain open.
The 5 V buck converter and its mount are deferred.
See the [review register](../../parts/README.md) for the required physical tests.

## Removable PSU cap

The [original cap rebuild](results/2026-12-28-cap-rebuild.txt) and [initial checks](results/2026-12-28-removable-cap.txt) cover the one-piece geometry. Use the [integrated results](#results) for travel and fastening. The front cap exports from `kevin-uhp350-cap.sc`. Both marks export from the saved designs. The checker tests withdrawal with the M3×8 fasteners seated, access to all four terminals at +25 mm and the straight cable gauges.

## Y chain

`python3 tools/checks/y_chain.py` reads the [SolidCraft reference](../../parts/y-chain/)
and checks the 32 closed bodies. For the [installed check](results/2026-12-29-cad-y-chain.txt)
pass the [linked printer assembly](../../cad/) as the argument. The script uses SolidCraft exports in
a temporary directory and needs NumPy, SciPy, trimesh, Shapely and manifold3d.

```sh
python3 tools/checks/y_chain.py cad/kevin-printer.sc \
  --bezel "$HOME/Downloads/printables-waveshare-4.3-dsi-v-minion/waveshare-4.3-dsi-v-minion-bezel-frame-colour1.stl"
```

`tools/verify.py` includes the reference check and accepts the same printer path in
`KEVIN_ASSEMBLY` for the installed check, e.g. `KEVIN_ASSEMBLY=cad/kevin-printer.sc python3 tools/verify.py out`. Without it the travel check is explicitly skipped.
The optional `--bezel` takes the flat 123 mm front frame for the 25° screen. Without it the script still checks the back plate. The 12-link model reaches both limits. Loaded cable routing remains open (#65). The checker records rear lid overlap for
reference. The owner accepted the access tradeoff in #66. `psu_mount.py` checks
the belt and accelerometer lane separately.

For the existing geometry checks, rebuild first from the repository root. Use a fresh output directory and only load trusted build files.
The front case exports from `kevin-front-case-bottom.sc` and `kevin-front-case-top.sc`. The rear case
uses `kevin-rear-case-bottom.sc` and `kevin-rear-case-top.sc`. The rear base supplies the SKR post,
split lid post and fan pocket samples. `kevin-uhp350-reinforced.sc` supplies both brackets and the upper nut seat sample.
Put `solidcraft-cli` on PATH or use its standard macOS app location.

```
python tools/verify.py out
python tools/checks/psu_mount.py out/psu-mount-build
```

| Script | Command, after `verify.py out` | Checks | Needs from outside |
|---|---|---|---|
| `solidcraft_design.py` | `solidcraft_design.py cad/kevin-printer.sc --export` | Stored file hashes, placements, path and address scan, seventeen component links, 18 installed STL comparisons, the arm, rear shell, motor, idler, screen and camera Bambu projects, PSU arm bores and two-way surface checks on thirteen parts. [Details](../../cad/#the-file) | SolidCraft CLI, NumPy, scipy, rtree and trimesh for fresh exports. Omit the flag for archive and path checks only. |
| `x_drive.py` | `x_drive.py cad/kevin-printer.sc [--part motor or --part idler]` | [Full upper wall, clean motor deck, four M5 seats, key access and slot nut insertion](results/2026-12-30-x-clean.txt), installed beam, rail and routed belt against the X ends, shifted motor and chain base on the camera carrier, idler hardware, roller insertion and axle reach. [Installed motor face and frame screws](results/2026-12-29-x-camera-drive.txt) supplement the chain fastener checks. | SolidCraft CLI, NumPy, trimesh and manifold3d |
| `psu_mount.py` | `psu_mount.py out/psu-mount-build [--y-belt belt.stl]` | Braces, both one-piece caps, supply, sensor lane, fasteners, Y belt, terminal access, bed faces and optional engraving | Optional SolidCraft Y belt export for CAD comparison |
| `psu_nuts.py` | `psu_nuts.py out/psu-mount-build [--assembly DIR] [--covers DIR] [--supply DIR]` | Four flange and four cap seats, sample, square nut paths, stops, retention and screw access | Optional world-space exports described below |
| `psu_back_cover.py` | `psu_back_cover.py out/psu-mount-build` | Short rear housing, closed return, removable inlet panel, snap lip, two square-nut paths and blind screw ends | Both generated bodies |
| `pi_mounts.py` | `pi_mounts.py out/front-case-build [alternate-base.stl]` | Continuous floor at the old post locations, M3 bores, Pi height, nut and screw insertion, slim hex key access. Also runs in `verify.py`. | None after the build |
| `front_case_and_screen.py` | `front_case_and_screen.py out/front-case-build out/screen-mount-build bezel-frame.stl frame.pkl` | Case, lid, screen plate, LCD and Pi against each other and the frame; lid and screen removal; nut seats and ways in; plugs on the GPIO header; overhangs | The screen's printed front frame; `frame.pkl` |
| `eva_fbs_9mm.py` | `eva_fbs_9mm.py out/eva-fbs-9mm-build` | FBS interfaces, 1 mm landing, matching 0.30 mm cover gap, fastener seats, belt and grabber envelopes, print faces | Optional `--assembly DIR` for the actual toolhead meshes |
| `skr_mounts.py` | `skr_mounts.py out/rear-case-build [assembly-base.stl]` | SKR 2 positions, base width, thin square nut paths and stops, two bridge steps, raised washers, M3×8 and matching sample. Also runs in `verify.py`. | Optional SolidCraft world-space export of `rear-base` at 0.004 mm chord |
| `rear_case_fans.py` | `rear_case_fans.py out/rear-case-build [--assembly DIR]` | Four 2510 pockets, 28 cells, roof, board, lid lift with exhaust, screw and nut paths, upper baffle insert depth, isolated layer starts and sample. Also runs in `verify.py`. | Optional world-space exports below |
| `lid_fans.py` | `lid_fans.py out/front-case-build out/rear-case-build [--assembly DIR]` | Both 4010 mounts, grille cells, 32 mm hole spacing, hex seats, bridge steps, installation, screw heads and lift. Included in `verify.py`. | Optional world-space exports below |
| `frame_parts.py` | `frame_parts.py occ.pkl frame.pkl` | Makes `frame.pkl`: the frame parts round the two corners as convex hulls | `occ.pkl` |
| `frame_artefacts.py` | `frame_artefacts.py out/front-case-build frame.pkl occ.pkl his-case.model` | Whether the two non-zero frame lines of the front case check are clashes or artefacts of the frame model | `frame.pkl`, `occ.pkl`, Squirrelbrain's case file |
| `travel.py` | imported by the others; `travel.py` alone prints its table | The bed, its carriage plate and block, every screw under the plate and the belt mount, as solids, and how a firmware Y places them. The one model of what moves (issue #30) | Nothing |
| `travel_from_step.py` | `travel_from_step.py occ.pkl` | Reads every number of `travel.py` again from Squirrelbrain's model, and moves his belt tensioner and carriage block against the idler to find the mechanical end of the travel. Exits non-zero if a number differs | `occ.pkl` |
| `carriage_sweep.py` | `carriage_sweep.py out [bezel-frame.stl]` | `travel.py` swept through firmware Y -6 to 185 against both cases, the screen's plate and LCD, the supply's brackets and stand-in: the nearest moving part to each, the gap, where, the same with 2 mm more travel, and the gap to a print. Exits non-zero if anything shares volume with what moves | Nothing. The screen's printed front frame is optional and reported as skipped without it. The stored result used `waveshare-4.3-dsi-v-minion-bezel-frame-colour1.stl`; the earlier drafts of the frame give other numbers for its row |
| `x_camera.py` | Called by `solidcraft_design.py cad/kevin-printer.sc --export` | Housing assembly, screw paths, trial barrel, gate and fixed seat | Verify physical hardware and cable. |
| `x_camera_sightlines.py` | `python3 tools/checks/x_camera_sightlines.py cad/kevin-printer.sc` | XZ carrier, chain seats, tie, trial lead, swept Z clearance, end-of-X fit, nozzle and centered bed field for 0…10 mm projection | No live video or moving cable. |
| `x_motor_cage.py` | `x_motor_cage.py out/x-motor-cage-9mm-build` | Compares both former chain attachment regions with Dan’s unmodified solid, including below the surface. Rejects residual holes, slots or pads and tests the restored upper wall on the print and assembly meshes. Runs in `verify.py`. | NumPy, trimesh and manifold3d |
| `case_on_frame.py` | `case_on_frame.py out/front-case-build out/rear-case-build out/screen-mount-build [his-case.model]` | Each bottom moved 6 mm from its place in the six directions, and the front bottom along its way on, against the corner plate and its bolt heads, the extrusions, the joining plate, the cast bracket, the side leg and the idler; each lid raised 45 mm against the same; the cable baffle seated and pulled out; its four screws in their holes. Exits non-zero if a lid is held by anything but the seated baffle or the front bottom's way on meets anything | Nothing for the frame. Squirrelbrain's case file for the baffle; without it that part is reported as skipped |

### Historical assembly checks

Use the [December 26 version](https://git.farh.net/farhoodlabs/printer-kevin/src/commit/37947a36560834768053ff90e13de337f9eb3ed3) for
the original hex seats, relay, stock front cover and complete machine. These results do not
establish fit on the revised pieces.

| Script | Command | Checks | Inputs |
|---|---|---|---|
| `psu_real_supply.py` | `psu_real_supply.py out/psu-mount-build supply-stl-folder ["Front cover whit logo RatRig.stl" "Back cover.stl" "IEC support.stl" "Side door whit logo RatRig.stl"]` | The brackets and Aldoale's covers against Mean Well's own model of the supply: what of it leaves the 220 × 62 × 31 box, the base's thickness, its mounting notches against the brackets' screw lines, clashes, and where his covers touch it. Exits non-zero if a line that must be 0 is not | One STL per body of Mean Well's `UHP-350(201111).stp`, written out of the owner's CAD model in the case frame; Aldoale's four files |
| `psu_front_cover.py` | `psu_front_cover.py out/psu-mount-build "Front cover whit logo RatRig.stl"` | Aldoale's front cover on the new front bracket: clashes with the bracket, supply, idler, extrusion, belt and everything that moves; its screw holes against the plate's; the nuts shut in; which sides of the leads' space are shut and a bundle of leads out through its opening. Exits non-zero if a line that must be 0 is not | His file, Printables 298752 |
| `front_case_nuts.py` | `front_case_nuts.py out/front-case-build [older-assembled-bottom.stl]` | Pushes a nut into each of the bottom's fifteen seats (lid, screen, Pi, relay), along the floor for the relay's four; lifts it out; tries to turn it and pull it through once seated; measures each slot's depth and its mouth in the file; says which nuts lie under a board. Exits non-zero if a seat fails | Nothing. The optional second file is an older bottom to compare: `assembled-bottom.stl` from an older `build.py` |
| `rear_case_nuts.py` | `rear_case_nuts.py out/rear-case-build [older-build-frame-bottom.stl]` | Pushes an M3 nut into each of the bottom's eight seats, along the floor for the board's four, and tries to turn it once seated. Exits non-zero if a seat fails | Nothing. The optional second file is an older bottom to compare, built from an older `build.py` |

## Screening the held meshes

Run `python3 tools/checks/layer_starts.py` on the existing custom STLs without rebuilding.
The [initial screening](results/2026-12-27-layer-starts.txt) checks ideal 0.20 mm sections.
It found zero disconnected starts even on the rear bottom that failed assembly and the
backplate with a slicer cantilever warning. It cannot check bridge sag, usable clearances,
tool access or the assembly sequence. All variants remain on hold.

## External inputs

- **FBS fit** checks the [ABS backplate and covers](../../parts/eva-fbs-9mm/). The build exports the plate and right cover from SolidCraft. The original inputs are the [three reference meshes](../../parts/eva-fbs-9mm/#sources). For the full check
  add `--assembly DIR` with these separate STL exports from the **original** assembly at the parked
  carriage position, in machine coordinates before any hardware moves. The check writes
  `assembled-belt.stl` for display in the build directory.

  | STL basename | Body |
  |---|---|
  | `clamp`, `x-belt-9mm` | `x-belt-grabber-9mm` and the original continuous 9 mm X loop |
  | `nut`, `bolt` | `M3s nut (2)` and `DIN 912 M3 40 mm (2)` |
  | `duct`, `blower`, `brace` | `duct 1.0`, `LOW_DOUBLE_MAIN` and `5015_BRACE` |
  | `chain`, `spacer` | `EVA_X_CHAIN_MOUNT` and `EVA_X_CHAIN_MOUNT_SPACER` |
  | `top` | `top_endstop_mgn12c_fi (1)` |

- **Removable IEC panel.** The current test uses the new SolidCraft panel and original
  housing design. The stock IEC plate used in historical runs is no longer needed.
- **[PSU marks](../../parts/psu-mount/#recessed-marks)** are included in the standard exports.
  Run `psu_mount.py` on the PSU build directory to check the 0.8 mm floor, size and remaining wall.

- **`occ.pkl`** is what `tools/stepbox.py` writes from Squirrelbrain's machine model,
  "RatRig_V-Minion with SB Mods 301223.step" ([Printables 310673](https://www.printables.com/model/310673-ratrig_v-minion-with-sb-mods)):
  `python tools/stepbox.py that.step occ.pkl`. The same file is stored whole inside `cad/kevin-printer.sc` and
  can be taken out of it ([how](../../cad/README.md#the-file)). `frame_parts.py` gave 92 parts from it.
- **The screen's front frame** is `waveshare-4.3-dsi-v-minion-bezel-frame-colour1.stl`, the frame already printed
  for kevin's screen. It is not in this repository.
- **Squirrelbrain's case file**, for `frame_artefacts.py` and for the baffle in `case_on_frame.py`: `3D/3dmodel.model` unzipped from his
  `V-Minion_Case_1.0.3mf` ([Printables 303376](https://www.printables.com/model/303376-ratrig-v-minion-electronics-enclosure)).

The [UHP hardware run](results/2026-12-28-psu-hardware.txt) used the current build and all three optional directories. The 35 supply exports were moved outward 3 mm with the assembly.
Export the aligned SolidCraft bodies in world coordinates, with no recentring. Use
`assembly-front.stl` and `assembly-rear.stl` for the brackets in `--assembly` and
`assembly-front-cap.stl` and `assembly-rear-cap.stl` in `--covers`. Keep the 35 individual
Mean Well bodies alone in `--supply`. One open terminal mesh uses its bounding box.
The test sweeps each fastener relative to the cover over 80 mm and checks the cover against
the bracket at 11 positions. Wiring, the actual tool and the full removal route need a bench check.

`psu_mount.py` uses the [frame dimensions](../../docs/frame-geometry.md) as box envelopes and
the supplied idler mesh. Its terminal tool paths use the UHP-350 assembly screw positions.
For #26 the owner confirmed M5 arm screws and belt clearance. Check the four shanks,
Ø5.5 mm bores, 6 mm bearing thickness and tool paths. Compare the upper pads with
the X−36 outer face of the printed pair at and above Z50. The owner's belt height
combined with the CAD X span is a screening envelope. The check reports distances
from plastic and excludes the unmodeled screw heads. No installed gap is inferred.

For comparison, export `Belt 650mm 9mm` from the aligned SolidCraft assembly in world
coordinates (mm, 0.004 mm chord). Pass that STL via `--y-belt`. The CAD comparison
runs alongside the reported belt height. Check actual belt tracking, screw heads and
running clearance through travel.

## Front and rear lid fans

For the [installed case checks](results/2026-12-28-cad-cases.txt), include the rear exports
described below. Add `front-case-base` as `front-base.stl` and `front-shell` as `front-lid.stl`
in the same printer coordinates. Pass that directory to `lid_fans.py` with `--assembly`.
Use the same bases as the optional inputs for `pi_mounts.py` and `skr_mounts.py`.
The [earlier run](results/2026-12-27-lid-fans-assembly.txt) predates the linked Pi base.

SolidCraft checked the four case halves, two simplified 4010s, eight M3×16 screws and eight
regular M3 nuts. Zero intersections and zero skipped pairs among those 22 bodies. The nominal
shank and nut references omit threads. Each grille has 19 independent through openings and
four recessed seats. The fan lies at Z43–53, with heads down to Z40. The front fan clears
the modeled Pi components by 8.1 mm, falling to 5.1 mm at the closest screw head.

In the 0.20 mm PETG slices, straight paths over the seats change direction between layers
23 and 24. Both exterior faces stay flat on the bed. Check actual bridge sag, screw length,
wire exits and hardware fit under [#59](https://git.farh.net/farhoodlabs/printer-kevin/issues/59).
The lift checks omit the baffles and real wires. The front check omits the screen and converter.

## SKR 2 sample and assembly

**Front bottom [#62](https://git.farh.net/farhoodlabs/printer-kevin/issues/62).**
`pi_mounts.py` checks the four Pi seats and `lid_fans.py` checks the three front lid seats.
Each check aligns the slot with `kevin-rear-lid-nut-sample.stl` and compares the cavity, flare,
stop and two bridge steps in both directions within 0.002 mm³. Separate gauges check the flat
floor and the extra straight entry of 3.1 mm on the Pi feet and 1.1 mm on the lid blocks.
The [Pi checks](results/2026-12-27-pi-mounts-assembly.txt) also gauge the 13 mm bevelled profiles,
the Ø6.8 mm rings and the 45° transitions. They sweep all four tilted screen nuts and gauge their
screws because one foot now joins the lower screen support. The owner confirmed nut fit in the rear sample.
Check the [Bambu Studio toolpaths](results/2026-12-27-front-bottom-bambu.txt) for two perpendicular
spans before the round walls on the A1 mini and P1S. Full assembly remains unverified.

**Rear bottom [#61](https://git.farh.net/farhoodlabs/printer-kevin/issues/61).**
The old hex sweep and whole-layer test passed despite the [unsupported loops](results/2026-12-27-rear-nut-roofs.svg).
`rear_case_fans.py` now gauges the DIN 562 insertion and pickup paths, anti-rotation walls,
flat stops, bearing lands and both roof steps. Check extrusion order separately in the
[revised slice](results/2026-12-27-rear-square-bridges.svg). With Standard @Kevin, Inland
PETG, 0.20 mm layers and supports off, inspect print XY (120, 128) on layers 125–127,
then (13.25, 85), (13.25, 110.75) and (104.75, 9.5) on layers 265–267. The two straight
spans should be perpendicular to one another and precede the round bore. Check the same
sequence on layers 23–25 of the split-post sample. Verify sag and hardware fit physically.

For the [SKR run](results/2026-12-27-skr-mounts-assembly.txt) and
[fan and lid run](results/2026-12-28-rear-case-assembly.txt), export `rear-base` and
`rear-shell` from the revised SolidCraft assembly as `assembly-base.stl` and
`assembly-lid.stl` in one directory. Use printer coordinates, compact flat faces, curved
faces by chord and a 0.004 mm chord. Pass the base file to `skr_mounts.py` and the
directory to `rear_case_fans.py --assembly`. All three samples must match the corresponding
sections of the installed base.

The board moved 12 mm toward the cross piece. Check the posts 28.7 and 105 mm back from
it, with a 13 mm slide from the cross-piece side for each thin square nut. The fan check
passes nominal frames down onto the shelf before lowering the board. It checks each grille
at three depths and gauges all 28 openings. The 203 mm² per bank is face area only.
The roof and bevel checks reject both earlier versions of the damaged lid.
For [#64](https://git.farh.net/farhoodlabs/printer-kevin/issues/64), `check_lid_bevel` also compares
the full wall across both ends of the filled area against the adjoining 45° planes. It checks for
both excess and missing volume within 0.02 mm³. The [slice comparison](results/2026-12-28-rear-bevel.txt)
records the former step and the updated Bambu Studio outer walls.

SolidCraft found zero intersections or skipped pairs among the two halves, four frame
references, eight fan screws and eight nuts. A separate scan of the two halves against
the printer returned 48 intersections. The hidden original case and its hardware account
for 45. The cable baffle overlaps the base by 12.13 mm³ and the lid by 14.31 mm³ across
a 0.032 mm offset. The [M6 head at X33](../../docs/frame-geometry.md) occupies 141.85 mm³
of the cross-piece wall. Check whether that screw is fitted and confirm the baffle position
on the actual printer. Both references remain unchanged. The scan omitted 11 mesh bodies,
including an obsolete lid mesh subsequently removed from the review copy.

The board, heatsinks and plugs use simplified envelopes. The fans omit blades and wiring.
The lift check samples 11 heights with the baffle detached. A physical endstop can still
obstruct removal. See the [assembly order](../../parts/rear-case/#hardware-and-proposed-assembly-order).
Full printer fit and driver cooling remain open.

## Results

Use an empty build directory to avoid stale outputs from retired parts.

### Fixed X camera, December 30

The [OV5640 bracket and both shells](../../parts/x-camera/) use linked designs.
The [assembly audit](results/2026-12-29-camera-x-assembly.txt) checks the captive nuts, wire exit,
two internal M3×8 screws, pilot walls, mark orientation and print surfaces. The [sightline study](results/2026-12-29-camera-x-rays.txt)
uses a trial lens and sampled nozzle positions. The [Bambu Studio checks](results/2026-12-29-camera-x-slice.txt)
cover the replacement plate with supports off. The motor-side face lies flat.
The [carrier-only plate for Stuart](results/2026-12-30-camera-stuart.txt) has a separate
triangle comparison and first-fit record. The housing, raw exports and combined
plate remain on hold. Check the actual camera, inserts and wire before assembly.

### Screen back plate, December 29

The [screen review](results/2026-12-29-screen-plate.txt) covers the six-wall
Stuart fit project, fasteners and screen removal. The assembly audit removes
the case tilt and compares both surfaces and all 4220 plate triangles.

### Square-nut rear shell, December 29

Run `python3 tools/checks/psu_bridges.py PATH/plate_1.gcode` on the unrotated,
single-shell Gru slice at 0.20 mm. The check uses the preceding layer and the
extruded line widths. It rejects turns inside the spans on layers 14, 26, 27
and 34, including perimeter moves before bridge infill. The five-wall trial fails
at L26. The [two-wall project](results/2026-12-29-iec-square.txt) passes.
`psu_back_cover.py` requires both DIN 562 entry paths, intact bearing lands,
stops, anti-rotation, isolation from the cavity, covered entries and blind tip relief.
The assembly audit compares the reviewed P1S mesh to the STL.

### Earlier insert shell, December 28

The [fit checks](results/2026-12-28-full-face-fit.txt) compare the entire perimeter and check the
centred inlet, snap lip, insert pilots, button seats, access order and opening-down orientation.
The [assembly audit](results/2026-12-28-full-face-cad.txt) tests both rear surfaces against fresh
exports in both directions with scipy and rtree. The [rebuild](results/2026-12-28-full-face-verify.txt)
covers all 21 STLs. [Bambu Studio](results/2026-12-28-full-face-bambu.txt) sliced both parts on
both printers. All parts remain on hold pending [review](../../AGENTS.md).

### PSU arm identification, December 29

The [Stuart project](../../parts/psu-mount/kevin-psu-arms-M5-A1-mini.3mf) pairs the
two M5 arms. The [plate review](results/2026-12-29-arms-stuart.txt) covers both
mesh transforms, the sliced bores, fastener access and the short bridge at Z3.2.

The current arm files end in `-M5.stl`. Run `solidcraft_design.py cad/kevin-printer.sc --export`
with Python to check both installed arms and both print files. Each frame bore is
measured 0.1, 3 and 5.9 mm into the 6 mm pad. The same check rejected the Ø6.4 mm
pair from `f82b1b2`. The Ø7 mm tool openings and Ø11.2 mm lower head seats are
common to both revisions. The physical pair remains unidentified under [#27](https://git.farh.net/farhoodlabs/printer-kevin/issues/27).

### Superseded flat rear seat and current M5 clearances, December 28

The [fit checks](results/2026-12-28-flat-seat-fit.txt) cover Ø5.5 mm bores, the two marks,
the external IEC panel, its flat seat and axial removal. The previous overhang passed
the disconnected-start check. The new seat check rejects it. The [Bambu Studio comparison](results/2026-12-28-flat-seat-bambu.txt)
covers both printers. The [rebuild](results/2026-12-28-flat-seat-verify.txt) includes Y travel.
See the [assembly audit](results/2026-12-28-flat-seat-cad.txt) for fresh exports.

### Earlier linked assembly, December 28

The [rebuild](results/2026-12-28-cad-verify.txt) checked 37 files for holds, reproduced
21 STLs byte for byte and ran the installed carrier check. The [fresh SolidCraft exports](results/2026-12-28-cad-sync.txt)
matched the volume and dimensions of all 15 installed custom parts within 0.02% and 0.02 mm.
The [case checks](results/2026-12-28-cad-cases.txt) and [arm and cap checks](results/2026-12-28-cad-psu.txt)
use installed geometry. The [bezel run](results/2026-12-29-cad-y-chain.txt) includes the separate screen frame.
The [frame issues](results/2026-12-28-case-on-frame.txt) remain open. The 12-link Y chain reaches both ends in the model.

### Earlier 50 mm revision with the failed ledge

The [PSU revision rebuild](results/2026-12-28-psu-verify.txt) reproduced all 21 meshes byte for byte.
The [cap check](results/2026-12-28-psu-caps.txt) covers both joints and the personal recesses.
The [IEC check](results/2026-12-28-iec-seat.txt) checks the flush panel, snap lip, PSU return, flange seat
and 53 mm wired allowance from the reference face. The physical latch and wires are untested.
The [heat sink trials](../../docs/frame-geometry.md#heat-sink-trial) use bounding boxes. The [carriage sweep](results/2026-12-28-psu-travel.txt) and
[installed Y-chain run](results/2026-12-28-psu-y-chain.txt) omit the external screen bezel.
[Bambu Studio](results/2026-12-28-psu-bambu.txt) sliced both new arms, the inlet panel and both personal caps
on the A1 mini and P1S profiles. All remain on hold.

### Before the paired caps

The December 28 [integrated rebuild](results/2026-12-28-integrated-verify.txt) reproduced 20
STLs. [Installed Y chain](results/2026-12-28-integrated-y-chain.txt) used the separate personal
assembly. The [carriage sweep](results/2026-12-28-carriage-sweep.txt) omits the external screen bezel.
The [frame test](results/2026-12-28-case-on-frame.txt) **fails** on the front lid at two bolt heads
and on the front base at the idler (#28, #67). It omits the external cable baffle.
The [previous PSU check](results/2026-12-28-integrated-psu.txt) verified the cap screw head paths and seats.
The [0.20 mm layer check](results/2026-12-28-layer-starts.txt) found no isolated starts.
Retention and repeated service remain open in [#57](https://git.farh.net/farhoodlabs/printer-kevin/issues/57).
These separate assembly checks are outside the default mesh rebuild.

### Earlier records

The 2026-12-27 [rebuild](results/2026-12-27-verify.txt), [PSU](results/2026-12-27-psu-mount.txt)
and [rear fit](results/2026-12-27-psu-back-cover.txt) results supersede the three corresponding
2026-12-26 records. Also see the [FBS fit](results/2026-12-27-eva-fbs-9mm.txt) and
[rear fan and lid](results/2026-12-27-rear-case-fans.txt) runs. The other checks retain their original dates. Versions were Python 3.14.8,
numpy 2.5.5, trimesh 5.2.6, manifold3d 4.0.0 and shapely 2.2.0.

In the earlier logs a number after `x` is the volume two solids share in mm³. Zero volume permits
faces to touch. The current PSU scripts fail on unexpected overlap above 0.001 mm³. The rebuild
exits nonzero on a failed script, a missing output, a different mesh or a failed mounting check.

Interpretation of historical results by revision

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
- The earlier `psu-back-cover` reported the 0.4 mm web in each stock rear bore at Y −144 to −143.6 and tested that
  no other portion obstructs the Ø3 path. The growing-box results illustrate the tight sliding fit.
- The rear checks require independent grille openings and an intact roof and bevel. See
  [assembly limits](#skr-2-sample-and-assembly) for the cable baffle and M6 head.

### December 26 results only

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
