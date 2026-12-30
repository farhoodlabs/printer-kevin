# kevin in SolidCraft

> [!CAUTION]
> **Print hold except for the [seven first-fit plates](../parts/README.md).** The December 30 assembly shows the current
> design. See the [part register](../parts/README.md) for the printed revisions and open checks.

Open [kevin-printer.sc](kevin-printer.sc) with the repository folder structure intact.
The [README render](kevin.png) uses the saved view `EVA | On Kevin`, with the grid and axes hidden.
SolidCraft links fifteen designs in [parts/](../parts/) and two simplified fan sets in
[references/](references/). Edit the linked part, refresh its link in the assembly and
rerun the [checks](#the-file) when it changes. The printer and supply STEP models are embedded.

The EVA toolhead parts are **ABS**. Other yellow accents use **Inland Yellow PETG**. The assembly, linked lids and PSU covers use
`#FFB51B` (RGB 255, 181, 27) as a visual estimate. The owner describes Kevin's yellow as
more orange than Bob's lemon yellow. No measured filament swatch is available.

Both caps include the recessed Farhood Labs F. The printer assembly has the M3 Pi base, 24 V entries, four rear driver fans, two lid fans,
a 12-link Y chain, the FBS backplate for the 9 mm X belt and the fixed X camera.
There is no relay. The buck mount is deferred. The heat sink trial is separate.

The [FBS backplate and right cable cover](../parts/eva-fbs-9mm/) are linked SolidCraft
parts. Use the saved views `EVA | On Kevin`, `EVA | Belt grabber and right cover`
and `EVA | Tension screw`. Both cable covers fit around the 9 mm belt band.
The right cover follows the new 45° lead-in with 0.30 mm clearance.

For the [fixed camera](../parts/x-camera/), select `OV5640 | Fixed camera on Kevin`,
then `OV5640 | Closed housing from bed` for the lens and end fasteners. See also
`OV5640 | Lens and saddle`, `Beam seats` and `Rear and wire gate`. The views
`OV5640 | Top cable tie` and `OV5640 | Feed strap` show the tie slots by the XZ joint.
The [mount-only plate for Stuart](../parts/x-camera/kevin-x-camera-mount-A1-mini.3mf) uses this carrier. It takes the two existing M3×16 chain screws and thin square nuts.
The [housing plate](../parts/x-camera/kevin-ov5640-housing-A1-mini.3mf) has the two linked halves.
The back supports the PCB in a 9.2 mm recess. The cover clears the connector and wire turn.
The trial lens is a Ø10 mm gauge extending 5 mm past the front. The beam, chain
and housing screws are modeled. Hide the cover and lens gauge to see the two
internal M3×8 screws and square nut pockets. The two M3 heat sets, beam
T-nuts, electronics and wire are absent. Use `Screen | On Kevin` and
`Screen | Front plate` to review the screen back plate on the case.

The UHP-350 sits 50 mm from the 3060. Four M5 screws clamp the arms to the frame with
6 mm grip. The Ø5.5 mm frame bores are unconfirmed on the [physical pair](../parts/README.md#psu-print-history). The removable caps
and the supply use separate M3 screws and thin square nuts.
The rear shell has a closed return. The removable IEC face meets the shell along the full perimeter
on matching relieved edges. Two locating lips sit in closed grooves behind the seam. See [PSU assembly](../parts/psu-mount/) for the hardware and print orientations.
The named views `UHP | IEC on Kevin`, `UHP | Removable IEC panel` and `UHP | IEC face and screws`
show the whole printer, installed joint and head-on view. The bought inlet and wires are absent.
`UHP | DIN 562 face joint` shows the two M3×8 buttons. Hide the IEC panel and
both buttons to see the nut entries. `iec-nut-outer` and `iec-nut-inner` are 5.5 × 5.5 × 1.8 mm
square hardware gauges in the shell. The [loading view](../parts/psu-mount/rear-load.png)
also hides the nuts. The 4 mm face and both lips are unchanged.

The [front lid and base](../parts/front-case/#how-it-sits-on-the-frame) still have frame
access issues. The [Y chain](../parts/y-chain/) shows all 12 links. The simulated bend reaches both limits.
Rear lid removal with the chain installed is an accepted compromise.

## Frame

Everything is in the case frame used across this repository: X out from the bed extrusion's side face (the front
case's side), Y forward from the cross piece's front face, Z up from the extrusions' underside.

## What is in it

Placements are row-major 3 × 4, the last column the shift in mm. "1" means the file is already in the case frame.

| In the design | What | By, and where from | Licence, as its page showed it | Placed |
|---|---|---|---|---|
| `V-Minion (Squirrelbrain's model)` | The machine: frame, belted Z, drag chains, EVA 3 toolhead, bed | Squirrelbrain, [Printables 310673](https://www.printables.com/model/310673-ratrig_v-minion-with-sb-mods) | CC BY-NC-SA 4.0 | `[-1,0,0,-0.5, 0,-1,0,-41.2, 0,0,1,0]` |
| `front-case-base`, `front-shell`, `screen-plate` | M3 Pi base, front lid and tilted screen plate | [Front case](../parts/front-case/), [screen mount](../parts/screen-mount/) | See part folders | 1 |
| `rear-base`, `rear-shell` | SKR 2 case with four 2510 pockets and hex grilles | [Rear case](../parts/rear-case/) | See part folder | `[0,1,0,0, -1,0,0,-30, 0,0,1,0]` |
| `kevin-2510-references.sc`, `kevin-4010-references.sc` | Fan and fastener envelopes only, no rotor or cables | [Fit references](references/) | GPL-3.0 | 1 |
| `psu-bracket-front`, `psu-bracket-rear`, `uhp-one-piece-cap`, `uhp-rear-shell`, `iec-inlet-panel` | M5 frame mounts and both end assemblies | [PSU mount](../parts/psu-mount/), front cap adapted from Rat Rig | GPL-3.0, front cap CC BY-NC-SA 4.0 | X −3.0321, Z −0.0488 from the part datum |
| `kevin-y-chain.sc` | Three-hole carrier and corrected frame foot | [Squirrelbrain and 6d6178](../parts/y-chain/) | CC BY-SA 4.0 | 1 |
| `kevin-fbs-backplate`, `kevin-fbs-panel-left`, `kevin-fbs-panel-right`, `x-belt-over-z` | Linked ABS backplate and right cover, embedded left cover and native 9 mm belt envelope | [EVA FBS revision and credits](../parts/eva-fbs-9mm/) | CC BY-NC-SA 4.0 | Plate `[1,0,0,47.7508, 0,0,-1,-73.6286, 0,1,0,185.1973]`, right `[0,0,-1,91.7508, -1,0,0,-77.1286, 0,1,0,204.5973]`, others 1 |
| `x-camera-mount` | XZ carrier with M5×10 beam, four M3×8 housing and M3×16 chain screws | [Native design](../parts/x-camera/kevin-x-camera-mount.sc) | GPL-3.0 | Under 2020 at X114 and X126, saved in assembly coordinates |
| `Kevin | 9 mm X motor cage` | Full upper wall over Z, four M5×10 screws, chain mount removed | [`parts/x-motor-cage-9mm`](../parts/x-motor-cage-9mm/), after Dan Cernogorsky | CC BY-NC-SA 4.0 | `[-1,0,0,160.067863, 0,0,1,-95.975907, 0,1,0,218.697316]` |
| `x-idler-14mm-9mm` | 14 mm axial pocket, 18.8 mm throat, linked solid | [Kevin’s adaptation of Dan Cernogorsky’s housing](../parts/x-idler-9mm/) | CC BY-NC-SA 4.0 | `[0,0,1,-154.032137, 1,0,0,-68.025907, 0,1,0,218.697316]` |
| `kevin x-back-cartesian-9mm`, `x-belt-grabber-9mm` | The 9 mm belt's carriage back and belt grabber | Dan Cernogorsky, [Printables 297798](https://www.printables.com/model/297798-ratrig-v-minion-9mm-x-belt-mod) | CC BY-NC-SA 4.0 | shifted 10.7 mm toward −X with the toolhead |
| `kevin x-belt-9mm` | Squirrelbrain's 6 mm X belt widened to 9 mm | from his model | CC BY-NC-SA 4.0 | 1 |
| `Phaetus Dragon HF` | The hotend | Phaetus, [Printables 850269](https://www.printables.com/model/850269) | Public domain | `[0,-1,0,69.83, -1,0,0,-36.42, 0,0,-1,261.25]` |
| `AMZ Stealthburner (for its Orbiter 2)` | Only its Orbiter 2 mock-up is in the tree; the stored file is the whole toolhead | djos_1475, [Printables 345237](https://www.printables.com/model/345237) | GPL-3.0 | `[-1,0,0,69.23, 0,-1,0,-44.74, 0,0,1,190]` |
| `panzer-cover-x1` | Faceted OV5640 cover with a 45° lens bevel and recessed F | [SolidCraft cover](../parts/x-camera/kevin-ov5640-cover.sc) adapted from Biny's housing | Original housing public domain, Farhood Labs mark | Lens X108 Y−102 Z185.7, 21° toward front and 12° down |
| `ov5640-back` | Linked back with PCB seat, wire exit and two captive nuts | [Native back](../parts/x-camera/kevin-ov5640-back.sc), interface from [Biny](https://www.printables.com/model/763681-webcam-mount-for-v-minion) | GPL-3.0, reference public domain | Clamped against the 12° seat |
| `ov5640-nut-upper`, `ov5640-nut-lower` | M3 DIN 562 hardware gauges | Native in assembly | GPL-3.0 | 5.5 mm square, 1.8 mm thick, nominal screw passage |
| `dj-spool-holder-front-mount` | The spool holder | DJ_Designs, [Printables 548546](https://www.printables.com/model/548546-v-minion-spool-holder-front-mounted) | CC BY-NC-SA | `[-1,0,0,-0.5, 0,-1,0,-41.2, 0,0,1,25]` |
| `filament-guide-belted-z-v2` | The filament guide on the belted Z's top | Marcin Miszewski, [Printables 404258](https://www.printables.com/model/404258-ratrig-v-minion-filament-guide-belted-z-v2) | CC BY-NC | `[1,0,0,83.89, 0,-1,0,41.94, 0,0,-1,361.5]` |
| `meanwell-uhp-350` | The UHP-350 power supply, 35 bodies | Mean Well, the 3D file on their UHP-350(R) product page (`UHP-350(201111).stp`) | Mean Well's | `[0,-1,0,-68.913, 0,0,-1,65.5, 1,0,0,-21.3188]` |

Drawn in the design as stand-ins, and labelled so: a 200 mm spool, two BTT ADXL345 boards (toolhead and bed), a
groove-mount collar for the Dragon (hidden).

## How it differs from Squirrelbrain's file

- Everything that rides on the X carriage is moved 10.7 mm toward −X. In his file the six X drag chain links on
  the toolhead end one link short of the loop; this closes it.
- His parts that kevin does not have are hidden, not deleted: his electronics case, the BMG drive, the V6 and
  Volcano, the EVA's front shroud, his accelerometer, the 6 mm carriage back, belt grabber and belt, the HD X motor
  cage with its endstop plate, and his spool arm. The earlier backplate, short 9 mm belts and kevin-fbs-belt are hidden. The visible belt reference follows the shifted pulley.
- The group that held his whole machine rigid is removed, so that parts can be moved.
- The 6 mm X motor pulley remains as a reference. His original X idler housing,
  roller assembly, axle and shims are hidden. The [14 mm housing](../parts/x-idler-9mm/)
  uses his three M5×10 screws and slot nuts. The native `X idler | hardware trial only`
  group shows the measured 12.8 mm bearing width and Ø17.8 mm flanges,
  two 0.5 mm shims, M5×30 axle and 1 mm head washer. See [#77](https://github.com/farhoodlabs/printer-kevin/issues/77).

## What in it is a guess

- The spool holder's height on the riser, and so the spool's (centre drawn at Z 165, from a camera picture).
- Where the bed's accelerometer board sits.
- The plate under the Orbiter is not drawn, and which of Squirrelbrain's adapter blocks holds the Dragon is not
  known. The nozzle tip is on his kit's nozzle plane.

## Print files

Use the individual [part folders](../parts/) for build orientation and print history.
Eighteen of the 24 rebuilt STLs correspond to installed parts. The other outputs include
samples and earlier driver fan accessories. The assembly check compares the 18 installed
exports for closed meshes, volume and dimensions. The rear shell, arm, motor, idler, screen and camera plates are checked triangle by triangle.
Run `python3 tools/checks/x_drive.py cad/kevin-printer.sc` separately to check fit.
The [shifted block](../tools/checks/results/2026-12-30-x-clean.txt) clears the belt by 1.65 mm.
The upper M5 pair is 13.5 mm apart and the lower pair 15 mm. All four slot nuts seat against the 2020 lips.
The camera carrier supports the XZ joint. Measure the longer belt on the machine.
Select `9 mm X | Clean motor deck` or `9 mm X | Flange clearance` in Named Views to inspect the joints.

## The file

From the repository root, with the [check dependencies](../tools/checks/) installed, run

```sh
python3 tools/print_hold.py
python3 tools/checks/solidcraft_design.py cad/kevin-printer.sc --export
KEVIN_ASSEMBLY=cad/kevin-printer.sc python3 tools/verify.py /tmp/kevin-rebuild
```

The [assembly check](../tools/checks/results/2026-12-30-x-clean-cad.txt) verifies stored
hashes, scans design text and STEP headers for personal paths and addresses, checks all
seventeen links in SolidCraft and compares fresh exports with the print files.
For the screen plate, all three FBS parts, the X motor cage and idler, camera bracket and both shells, both PSU arms and both rear PSU parts,
it rotates the installed bodies into print orientation and checks every vertex and triangle
centre against the other surface in both directions. This check uses scipy and rtree.
Other parts still require individual surface checks and [full-model review](../AGENTS.md).
Omit `--export` for
an archive and path check without opening SolidCraft. The [installed Y check](../tools/checks/results/2026-12-29-cad-y-chain.txt)
also used the external screen bezel.

For inspection in the app, set `OUT` in [export-stls.ts](export-stls.ts) to an empty
scratch folder and run it with Kevin active. Pass that folder in place of `--export`.
These exports stay in assembly coordinates and must stay separate from the print files.

SolidCraft stores imported STEP files in the archive under their SHA-256 names.
Extract the originals for the frame and supply checks with

```sh
unzip -p cad/kevin-printer.sc blobs/7bc1f42657f97e8a05659585ed9884d4366d4c0210438e4a7d2419482fa1bed2.step > v-minion-sb-mods.step
unzip -p cad/kevin-printer.sc blobs/396c44169013ec79860b6707cdf136536b4c9e27d7fa20214d4632aff16e8dcd.step > meanwell-uhp-350.step
```

The [December 26 snapshot and nine-part export recipe](https://github.com/farhoodlabs/printer-kevin/tree/2d39dc931c4793b79ff31b753fe8d1460716d96c/cad)
remain available in history.
