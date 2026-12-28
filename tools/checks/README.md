# Checks

> [!CAUTION]
> **PRINT HOLD — ALL PARTS. DO NOT PRINT.** Treat every design and variant as suspect.
> Extensive printability and hands-on assembly validation are outstanding. This overrides all
> earlier print advice, CAD checks, slicer results and reports of a part being fitted.
> [Individual holds and required tests](../../parts/README.md)

These scripts check the generated parts against each other and the frame. They measure shared volumes
with `manifold3d`. The PSU checks also test hole positions, print surfaces and tool paths.
[`docs/decisions.md`](../../docs/decisions.md) says which decision rests on which.

Check the hold labels with `python3 tools/print_hold.py`. It also matches the [case files](../../parts/README.md#case-print-history)
and [PSU arms and public caps](../../parts/README.md#psu-print-history) by SHA-256.
The personal cap has its own entry and stays outside the public build. A changed file
starts with no reported print. Print status has no effect on the hold. No CAD rebuild is needed.
A zero exit code means the labels are in place. All designs remain on hold. The current rebuild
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

The [current rebuild](results/2026-12-28-cap-rebuild.txt) and [cap checks](results/2026-12-28-removable-cap.txt) supersede the old front door checks. Both cap variants export from `kevin-uhp350-cap.sc`. The optional personal build has a recessed mark. The checker tests withdrawal with the M3×8 fasteners seated, access to all four terminals at +25 mm and the straight cable gauges.

## Y chain

`python3 tools/checks/y_chain.py` reads the [SolidCraft reference](../../parts/y-chain/)
and checks the 30 closed bodies. For the [installed check](results/2026-12-28-y-chain.txt)
pass the private printer assembly as the argument. The script uses SolidCraft exports in
a temporary directory and needs NumPy, SciPy, trimesh, Shapely and manifold3d.

```sh
python3 tools/checks/y_chain.py "$HOME/Downloads/Kevin-Y-Chain/CAD/Review/kevin-printer-removable-cap.sc" \
  --bezel "$HOME/Downloads/printables-waveshare-4.3-dsi-v-minion/waveshare-4.3-dsi-v-minion-bezel-frame-colour1.stl"
```

`tools/verify.py` includes the reference check and accepts the same printer path in
`KEVIN_ASSEMBLY` for the installed check. Without it the travel check is explicitly skipped.
The optional `--bezel` takes the flat 123 mm front frame for the 25° screen. Without it the script still checks the back plate. The ten-link reach limit remains open (#65). The checker records rear lid overlap for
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
| `psu_mount.py` | `psu_mount.py out/psu-mount-build [--y-belt belt.stl]` | Braces, both removable caps, supply, rear panel, sensor lane, fasteners, Y belt, terminal access, camera sweep, bed faces and optional engraving | Optional SolidCraft Y belt export for exact gaps |
| `psu_nuts.py` | `psu_nuts.py out/psu-mount-build [--assembly DIR] [--covers DIR] [--supply DIR]` | Four slots, sample, square nut insertion, stops, 2 mm walls, cover clearance and screw access | Optional world-space exports described below |
| `psu_back_cover.py` | `psu_back_cover.py out/psu-mount-build back.stl door.stl --iec iec.stl` | Stock rear cover, screw passages, panel removal and IEC support | Original back cover from Printables 298752. Original door and IEC support are optional |
| `pi_mounts.py` | `pi_mounts.py out/front-case-build [alternate-base.stl]` | Continuous floor at the old post locations, M3 bores, Pi height, nut and screw insertion, slim hex key access. Also runs in `verify.py`. | None after the build |
| `front_case_and_screen.py` | `front_case_and_screen.py out/front-case-build out/screen-mount-build bezel-frame.stl frame.pkl` | Case, lid, screen plate, LCD and Pi against each other and the frame; lid and screen removal; nut seats and ways in; plugs on the GPIO header; overhangs | The screen's printed front frame; `frame.pkl` |
| `camera_arm.py` | `camera_arm.py out/camera-arm-build out/front-case-build out/screen-mount-build bezel-frame.stl parts/psu-mount/ratrig-y_idler.stl` | The arm on the idler against the idler, the front case, the screen and the bed; both M8; a C920 at each tilt | The screen's printed front frame |
| `eva_fbs_9mm.py` | `eva_fbs_9mm.py out/eva-fbs-9mm-build` | FBS interfaces, fastener seats, belt and grabber envelopes, covers, print faces | Optional `--assembly DIR` for the actual toolhead meshes |
| `skr_mounts.py` | `skr_mounts.py out/rear-case-build [assembly-base.stl]` | SKR 2 positions, base width, thin square nut paths and stops, two bridge steps, raised washers, M3×8 and matching sample. Also runs in `verify.py`. | Optional SolidCraft world-space export of `rear-base` at 0.004 mm chord |
| `rear_case_fans.py` | `rear_case_fans.py out/rear-case-build [--assembly DIR]` | Four 2510 pockets, 28 cells, roof, board, lid lift with exhaust, screw and nut paths, upper baffle insert depth, isolated layer starts and sample. Also runs in `verify.py`. | Optional world-space exports below |
| `lid_fans.py` | `lid_fans.py out/front-case-build out/rear-case-build [--assembly DIR]` | Both 4010 mounts, grille cells, 32 mm hole spacing, hex seats, bridge steps, installation, screw heads and lift. Included in `verify.py`. | Optional world-space exports below |
| `frame_parts.py` | `frame_parts.py occ.pkl frame.pkl` | Makes `frame.pkl`: the frame parts round the two corners as convex hulls | `occ.pkl` |
| `frame_artefacts.py` | `frame_artefacts.py out/front-case-build frame.pkl occ.pkl his-case.model` | Whether the two non-zero frame lines of the front case check are clashes or artefacts of the frame model | `frame.pkl`, `occ.pkl`, Squirrelbrain's case file |

## Screening the held meshes

Run `python3 tools/checks/layer_starts.py` on the existing custom STLs without rebuilding.
The [initial screening](results/2026-12-27-layer-starts.txt) checks ideal 0.20 mm sections.
It found zero disconnected starts even on the rear bottom that failed assembly and the
backplate with a slicer cantilever warning. It cannot check bridge sag, usable clearances,
tool access or the assembly sequence. All variants remain on hold.

## External inputs

- **FBS fit** uses the [three reference meshes](../../parts/eva-fbs-9mm/#sources). For the full check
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

- **Rear cover parts** from [Aldoale](https://www.printables.com/model/298752-uhp-350-power-supply-for-ratring-v-minion-slim-sup).
  Use the original exported coordinates. The script applies the 43.8 mm correction for the exploded
  placement and reads the supply position from the build. The new plain panel is always checked.
- **Personal PSU mark** only for the [optional SVG build](../../parts/psu-mount/#personal-build).
  Run `psu_mount.py` on that output directory to check the 0.8 mm floor, size and remaining wall.

- **`occ.pkl`** is what `tools/stepbox.py` writes from Squirrelbrain's machine model,
  "RatRig_V-Minion with SB Mods 301223.step" ([Printables 310673](https://www.printables.com/model/310673-ratrig_v-minion-with-sb-mods)):
  `python tools/stepbox.py that.step occ.pkl`. The model is his and is not copied here. `frame_parts.py` gave
  92 parts from it.
- **The screen's front frame** is `waveshare-4.3-dsi-v-minion-bezel-frame-colour1.stl`, the frame already printed
  for kevin's screen. It is not in this repository.
- **Squirrelbrain's case file**, for `frame_artefacts.py` only: `3D/3dmodel.model` unzipped from his
  `V-Minion_Case_1.0.3mf` ([Printables 303376](https://www.printables.com/model/303376-ratrig-v-minion-electronics-enclosure)).

The [UHP hardware run](results/2026-12-27-psu-nuts.txt) used all three optional directories.
Export the aligned SolidCraft bodies in world coordinates, with no recentring. Use
`assembly-front.stl` and `assembly-rear.stl` for the brackets in `--assembly` and
`kevin-farhood-endcap.stl` and `aldoale-back-cover.stl` in `--covers`. Keep the 35 individual
Mean Well bodies alone in `--supply`. One open terminal mesh uses its bounding box.
The test sweeps each fastener relative to the cover over 80 mm and checks the cover against
the bracket at 11 positions. Wiring, the actual tool and the full removal route need a bench check.

`psu_mount.py` uses the [frame dimensions](../../docs/frame-geometry.md) as box envelopes and
the supplied idler mesh. Its terminal tool paths use the UHP-350 assembly screw positions.
For the recorded #26 check, export just `Belt 650mm 9mm` from the aligned SolidCraft assembly
in world coordinates (mm, 0.004 mm chord). Pass that STL via `--y-belt`. The check aligns the
extrusion datum and measures all four M6 heads. Without the file it reports the skipped measurement
and checks a bounding box down to Z51.75. Both runs report the earlier Z49.4 conflict separately.
A copy of the belt lowered by 2 mm must fail at the front upper M6. These checks cover a fixed
model of the belt runs. Actual tooth profile, tension, movement and installed screw heads still need checking.

## Front and rear lid fans

For the [two-lid check](results/2026-12-27-lid-fans-assembly.txt) include the rear exports
described below. Add `front-case-bottom` as `front-base.stl` and `front-shell` as `front-lid.stl`
in the same printer coordinates. Pass that directory with `--assembly`. Both previous lids fail
the revised aperture check. In the repository meshes, the changes are confined to 42 × 42 mm
at each fan. The private assembly used an earlier front lid. Its replacement is the current
repository lid. The older assembly base was checked separately at the installed position.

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

The 2026-12-27 [rebuild](results/2026-12-27-verify.txt), [PSU](results/2026-12-27-psu-mount.txt)
and [rear fit](results/2026-12-27-psu-back-cover.txt) results supersede the three corresponding
2026-12-26 records. Also see the [FBS fit](results/2026-12-27-eva-fbs-9mm.txt) and
[rear fan and lid](results/2026-12-27-rear-case-fans.txt) runs. The other checks retain their original dates. Versions were Python 3.14.8,
numpy 2.5.5, trimesh 5.2.6, manifold3d 4.0.0 and shapely 2.2.0.

In the earlier logs a number after `x` is the volume two solids share in mm³. Zero volume permits
faces to touch. The current PSU scripts fail on unexpected overlap above 0.001 mm³. The rebuild
exits nonzero on a failed script, a missing output, a different mesh or a failed mounting check.

Lines that are not zero, and why:

- `psu-mount`: a C920 at +45° reaches over the bed (the README says so: 30° is the limit).
- `front-case-and-screen`:
  - the cross piece against the bottom (34.84) and the lid (5.56), and the cast corner against the lid (800.22).
    `frame_artefacts.py` tests both: the first is a film 0.024 mm thick from rounding the frame's position, the
    second is the convex hull standing in for the cast corner (Squirrelbrain's own lid shares 802.06 with the
    same hull in his own corner);
  - the Pi lifted straight up 30 mm (173.119): expected, it comes out by lifting 12, sliding 9, then lifting;
  - the Pi raised 12 mm with the screen on (3.124 against the plate): expected, the screen comes off first.
- `camera-arm`: a C920 at +45° is over the bed (8299.847), and at +60° the adapter also touches the arm
  (149.108). The README gives 30° as the limit.
- `psu-back-cover` reports the 0.4 mm web in each stock rear bore at Y −144 to −143.6 and tests that
  no other portion obstructs the Ø3 path. The growing-box results illustrate the tight sliding fit.
- The rear checks require independent grille openings and an intact roof and bevel. See
  [assembly limits](#skr-2-sample-and-assembly) for the cable baffle and M6 head.

These scripts check the designs as they are now. The scripts for designs that were replaced were not kept.
