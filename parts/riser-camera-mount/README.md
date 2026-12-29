# OV5640 on the Z riser

**Revised bracket, front and back · unprinted.** The owner printed the previous bracket
and both halves of the insert housing. Those results belong to the previous revision.
The real camera has yet to arrive. Check the board, lens and plug against the dimensions below
before committing more filament. [Fit record #54](https://git.farh.net/farhoodlabs/printer-kevin/issues/54).

[![Complete Kevin assembly, spool removed](on-kevin.png)](../../cad/kevin-printer.sc)

[Spool fitted](spool-on.png) · [Lens face](lens.png) · [Installed bracket](installed.png) ·
[Back with spool and holder hidden](rear-face.png) · [Cable outlet](port.png)

## How the halves close

Both black shells follow the same taper and rear facets. The front wraps around both
ends of the back. Two **thin M3 DIN 562 nuts** drop into the back from the board side.
Their flats seat against stops and the front traps them. The pivot screws pass through
the bracket and front cheeks into the nuts. No heat-set inserts or extra case screws.

| Inside with the front hidden | Lower nut and cable entry |
|---|---|
| ![Both square nuts in the installed back](inside.png) | ![Lower square nut and open channel](nut.png) |

The side opening lets an attached lead drop into the rear outlet without passing
the plug through it. A 4.9 mm tongue on the front closes the 5.4 mm side opening.
The 45° ramp under the tongue builds from the front wall. The single 10.5 mm
[Farhood Labs F](https://git.farh.net/farhoodlabs/logos/src/branch/main/alternates/f-side/farhood-labs-f-mark-mono.svg)
is recessed 0.4 mm below the lens and reads upright with the cable down.

The old bracket spine blocked the cable bend into the lower slot. Moving the pivot
4.25 mm toward the bed and the slot 4.05 mm keeps the two M6 rail screws in place.
The pivot now sits 6.25 mm beyond the riser edge, 9 mm in front of it. Kevin shows
the camera at 17°. The [bracket](preview.png) and the front share a 1.5 mm rim bevel.

## Hardware and fit

| Joint | Hardware | Check |
|---|---|---|
| Pivots | 2 × M3×10 socket heads and 2 × thin M3 DIN 562 nuts, 5.5 × 5.5 × 1.8 mm | Ø3.4 mm passages, Ø6.6 mm head seats, 2.2 mm floors. The nuts slide into 6 × 2.4 mm seats. The M3×8 screws from the insert design are too short for full engagement. |
| Rail | 2 × M6×12 socket heads and matching T-nuts | Bed-side slot, 60 mm centres, Ø6.5 mm bores, Ø11.6 mm recesses. The 4 mm floors leave 8 mm of screw beyond the bracket. |
| Camera | Trial board envelope 62.5 × 13 × 1.6 mm | Nest 63.3 × 13.3 mm with a 1.7 mm edge gap. Lens throat Ø10.75 mm, centre 1.4 mm below housing centre. Check both faces for components and connector clearance. |
| Cable | Trial Ø4.5 mm lead on an 8 mm centreline radius | The 6.2 mm bracket slot opens toward the riser and narrows to a 2.8 mm roof. Actual bend radius and strain relief are unknown. |

1. Lay the back flat, inside up. Seat both nuts to the stops. Place the camera lens
   up with the connector at the lower end. Feed the wire sideways into the back exit.
2. Bring the lens face straight down over the board. Guide the tongue into the
   side opening. Check for rocking, pinched leads and pressure on the lens or board.
3. Hold the halves together and slide them between the bracket ears. Start both M3×10
   screws on the bench. Check engagement before tightening. Each screw reaches 1.5 mm
   past the nut, with 0.8 mm nominal tip clearance before taking up the 0.25 mm
   bracket gap and 0.20 mm cheek gap at that end. Verify that neither bottoms out.
   A straight 50 mm key below the lower pivot hits the front lid on the machine.
4. Remove the spool. Lay the lead into the [bracket opening](cable-window.png) and
   install the M6 screws. Check T-nut engagement, LED diffuser clearance, aim and
   cable slack through travel. Refit the spool and check flange runout.

## Files and verification

**FIT PRINT ONLY** · [Stuart, all three revised parts](kevin-ov5640-square-nut-A1-mini.3mf).
A1 mini, black Generic PETG, textured PEI, 0.4 mm nozzle, 0.20 mm Standard, Arachne,
zero elephant foot compensation, four walls, 30% gyroid, no brim or supports.
The saved plate estimates 1 h 24 min and 27.57 g. Use the saved orientations.

> **PRINT HOLD — ALL OTHER FILES.** The individual STLs are verification exports.

| Native SolidCraft source | Verification export | Bed face and dimensions |
|---|---|---|
| **HOLD** [kevin-riser-camera-mount.sc](kevin-riser-camera-mount.sc) | **HOLD** [kevin-riser-camera-mount.stl](kevin-riser-camera-mount.stl) | Rail down, 95.4 × 39.05 × 16.6 mm |
| **HOLD** [kevin-ov5640-cover.sc](kevin-ov5640-cover.sc) | **HOLD** [kevin-ov5640-cover.stl](kevin-ov5640-cover.stl) | Lens down, 82.5 × 19.6 × 14.2 mm |
| **HOLD** [kevin-ov5640-back.sc](kevin-ov5640-back.sc) | **HOLD** [kevin-ov5640-back.stl](kevin-ov5640-back.stl) | Back down, both slots up, 78.3 × 16 × 9 mm |

[build.py](build.py) exports the three linked sources on their marked print faces.
The [assembly check](../../tools/checks/results/2026-12-29-camera-square-assembly.txt)
compares installed surfaces, print meshes and Bambu objects. The 0–25° sweep at 1°
intervals gives 2.38 mm minimum to the assumed spool flange and 0.42 mm to the
trial wire. The wire and board are test gauges. The model includes the two nuts
and four screws. [Slice checks](../../tools/checks/results/2026-12-29-camera-square.txt).

The camera interface is based on Biny's [OV5640 housing](https://www.printables.com/model/763681-webcam-mount-for-v-minion),
after Slidr's PanzerObserver. The [front spool holder](https://www.printables.com/model/548546-v-minion-spool-holder-front-mounted)
is by DJ_Designs. See the [CAD inventory](../../cad/) for licences and placement.
