# kevin in SolidCraft

> [!CAUTION]
> **PRINT HOLD — ALL PARTS. DO NOT PRINT.** This is the December 26 assembly snapshot.
> It predates the revised cases, UHP arms and cap, and installed Y chain. Its part descriptions
> and exports apply to that revision only. Use the [part register](../parts/README.md) for
> the current individual designs, print reports and outstanding checks.

`kevin-printer.sc` is the whole machine as one SolidCraft design: Squirrelbrain's
V-Minion with kevin's differences, the third-party parts kevin carries, Mean Well's model of the power supply, and
the parts drawn in this repository, each where it sits on the machine.

Use it to inspect historical geometry. The current personal assembly is separate.

## Frame

Everything is in the case frame used across this repository: X out from the bed extrusion's side face (the front
case's side), Y forward from the cross piece's front face, Z up from the extrusions' underside.

## What is in it

Placements are row-major 3 × 4, the last column the shift in mm. "1" means the file is already in the case frame.

| In the design | What | By, and where from | Licence, as its page showed it | Placed |
|---|---|---|---|---|
| `V-Minion (Squirrelbrain's model)` | The machine: frame, belted Z, drag chains, EVA 3 toolhead, bed | Squirrelbrain, [Printables 310673](https://www.printables.com/model/310673-ratrig_v-minion-with-sb-mods) | CC BY-NC-SA 4.0 | `[-1,0,0,-0.5, 0,-1,0,-41.2, 0,0,1,0]` |
| `kevin front-case-bottom`, `front-case-lid`, `screen-plate`, `rear-case-bottom`, `rear-case-lid` | The two cases and the screen's plate | [`parts/front-case`](../parts/front-case/), [`parts/rear-case`](../parts/rear-case/), [`parts/screen-mount`](../parts/screen-mount/) | As those folders say | 1 |
| `kevin psu-bracket-front`, `psu-bracket-rear` | The supply's two brackets | [`parts/psu-mount`](../parts/psu-mount/) | GPL-3.0 | 1 |
| `riser-camera-mount` | The camera mount on the Z riser, drawn in the design itself | [`parts/riser-camera-mount`](../parts/riser-camera-mount/) | GPL-3.0 | 1 |
| `kevin x-motor-cage-9mm` | The 9 mm X motor cage with the chain base's mount | [`parts/x-motor-cage-9mm`](../parts/x-motor-cage-9mm/), after Dan Cernogorsky | CC BY-NC-SA 4.0 | 1 |
| `kevin x-back-cartesian-9mm`, `x-belt-grabber-9mm` | The 9 mm belt's carriage back and belt grabber | Dan Cernogorsky, [Printables 297798](https://www.printables.com/model/297798-ratrig-v-minion-9mm-x-belt-mod) | CC BY-NC-SA 4.0 | shifted 10.7 mm toward −X with the toolhead |
| `kevin x-belt-9mm` | Squirrelbrain's 6 mm X belt widened to 9 mm | from his model | CC BY-NC-SA 4.0 | 1 |
| `Phaetus Dragon HF` | The hotend | Phaetus, [Printables 850269](https://www.printables.com/model/850269) | Public domain | `[0,-1,0,69.83, -1,0,0,-36.42, 0,0,-1,261.25]` |
| `AMZ Stealthburner (for its Orbiter 2)` | Only its Orbiter 2 mock-up is in the tree; the stored file is the whole toolhead | djos_1475, [Printables 345237](https://www.printables.com/model/345237) | GPL-3.0 | `[-1,0,0,69.23, 0,-1,0,-44.74, 0,0,1,190]` |
| `panzer-cover-x1`, `panzer-body-x1` | The OV5640 camera's housing, turned 17° to the bed | Biny, [Printables 763681](https://www.printables.com/model/763681-webcam-mount-for-v-minion) | Public domain | on the mount's axis, X 113, Y 9 |
| `dj-spool-holder-front-mount` | The spool holder | DJ_Designs, [Printables 548546](https://www.printables.com/model/548546-v-minion-spool-holder-front-mounted) | CC BY-NC-SA | `[-1,0,0,-0.5, 0,-1,0,-41.2, 0,0,1,25]` |
| `filament-guide-belted-z-v2` | The filament guide on the belted Z's top | Marcin Miszewski, [Printables 404258](https://www.printables.com/model/404258-ratrig-v-minion-filament-guide-belted-z-v2) | CC BY-NC | `[1,0,0,83.89, 0,-1,0,41.94, 0,0,-1,361.5]` |
| `aldoale-front-cover`, `aldoale-back-cover`, `aldoale-iec-support`, `aldoale-side-door` | The supply's four covers, as he drew them | Aldoale, [Printables 298752](https://www.printables.com/model/298752-uhp-350-power-supply-for-ratring-v-minion-slim-sup) | CC BY-ND | `[0,-1,0,-60.5, 0,0,1,T, -1,0,0,35.55]`, T −45.0 for the front cover and 98.8 for the other three |
| `meanwell-uhp-350` | The UHP-350 power supply, 19 bodies | Mean Well, the 3D file on their UHP-350(R) product page (`UHP-350(201111).stp`) | Mean Well's | `[0,-1,0,-65.88, 0,0,-1,65.5, 1,0,0,-18.57]` |

Drawn in the design as stand-ins, and labelled so: a 200 mm spool, two BTT ADXL345 boards (toolhead and bed), a
groove-mount collar for the Dragon (hidden).

## How it differs from Squirrelbrain's file

- Everything that rides on the X carriage is moved 10.7 mm toward −X. In his file the six X drag chain links on
  the toolhead end one link short of the loop; this closes it.
- His parts that kevin does not have are hidden, not deleted: his electronics case, the BMG drive, the V6 and
  Volcano, the EVA's front shroud, his accelerometer, the 6 mm carriage back, belt grabber and belt, the HD X motor
  cage with its endstop plate, and his spool arm. 17 bodies by name and 53 placements.
- The group that held his whole machine rigid is removed, so that parts can be moved.
- The X pulley and idler are still his 6 mm ones.

## What in it is a guess

- The spool holder's height on the riser, and so the spool's (centre drawn at Z 165, from a camera picture).
- Where the bed's accelerometer board sits.
- The plate under the Orbiter is not drawn, and which of Squirrelbrain's adapter blocks holds the Dragon is not
  known. The nozzle tip is on his kit's nozzle plane.

## Print files

Eight of the nine parts are the Python scripts' meshes turned into solids: closed and the right size, but faceted
and without features. Their source is in the December 26 revision at `37947a3`. `riser-camera-mount` alone is drawn in the design,
and its script draws the same shape.

[`export-stls.ts`](export-stls.ts) exports all nine, each lying on the face it prints on. SolidCraft does not keep
print faces in a saved design, so the recipe marks them on every run. Set `OUT` at its top to a folder SolidCraft
may write to and run it with the design open.

## The file

- A SolidCraft design is a zip. `blobs/` holds every imported STEP file whole, named by its SHA-256, so the inputs
  the checks in [`tools/checks`](../tools/checks/) ask for can be taken straight out of it:

  ```
  unzip -p cad/kevin-printer.sc blobs/7bc1f42657f97e8a05659585ed9884d4366d4c0210438e4a7d2419482fa1bed2.step > v-minion-sb-mods.step
  unzip -p cad/kevin-printer.sc blobs/396c44169013ec79860b6707cdf136536b4c9e27d7fa20214d4632aff16e8dcd.step > meanwell-uhp-350.step
  ```

  The parts that came in as STL (Aldoale's, DJ_Designs', Biny's, the filament guide) are stored as meshes, not as
  their STL files.
- `python tools/checks/solidcraft_design.py cad/kevin-printer.sc [export-folder]` lists what the file holds, tests
  every stored file against its hash, searches the design's text for paths, addresses and e-mail addresses, and
  compares the exports with the print files.
  [Result](../tools/checks/results/2026-12-26-solidcraft-design.txt).
- It is 90.6 MB, saved with SolidCraft's smallest compression and with the built solids inside. It holds no
  display meshes, so SolidCraft meshes every body again when it opens: about a quarter of an hour on ten
  threads on 2026-12-26. Each new version adds its whole size to this repository's history.
- Opened once, on 2026-12-26, from a folder with none of the source files beside it: 46 features, no errors,
  417 components, and the two bodies measured (`riser-camera-mount`, `psu-bracket-front`) have the volumes they
  have in the working design.
- The copy here is the design as it stood on 2026-12-26 after pull request #48. The design is worked on outside
  the repository (SolidCraft's MCP server writes only to its own folder) and copied here.
