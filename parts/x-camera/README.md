# OV5640 and XZ chain carrier

**PRINT HOLD — ALL PARTS.** The carrier needs a support-free redesign. Do not print the current plate.

Kevin’s [full assembly](../../cad/kevin-printer.sc) now places
the X motor over the Z rail. The black carrier supports the existing chain joint and
fixes the lens **8 mm above the nozzle, 12° down and 21° toward the front**.
The carrier, horizontal cover and square-nut back are unprinted. The earlier riser
bracket and insert shells printed successfully and are retired. [Fit record #54](https://git.farh.net/farhoodlabs/printer-kevin/issues/54).

[![Carrier and closed housing](module.png)](kevin-x-camera-mount.sc)

| On Kevin | Mounting details |
|---|---|
| [![Whole printer](on-kevin.png)](../../cad/kevin-printer.sc) | ![Lens, duct and shifted motor](lens.png) |
| ![M5 beam screws](seats.png) | ![Rear rib and cable outlet](rear.png) |
| ![Chain base, nut entries and tie slots](tie.png) | ![Tie return and nut slots](feed.png) |

## Framing

![Simulated view at first layer and Z60](framing.png)

The nominal front of the lens is X108 Y−102 Z185.7 in the saved assembly.
The Ø10 mm barrel gauge projects 5 mm beyond the 10.75 mm throat. The board sits
3.5 mm behind the face. Verify lens diameter, projection, focus and image rotation.

The [ray check](../../tools/checks/results/2026-12-29-camera-x-rays.txt) assumes
an uncropped landscape 4∶3 sensor and a 160° diagonal equidistant fisheye. The
lip and extrusion point clear the modeled hardware at all 185 X samples for
0–10 mm of projection. With 5 mm projection the centered bed fits through Z38.
The near edge starts to leave the frame around Z39. About 1.3% of the sheet
grid falls outside the frame at Z60, 4.9% at Z90 and 27% at Z180. A print,
wiring, optical crop or the moving chain can obscure the view.

## Installation and fit checks

1. Move the [printed motor block](../x-motor-cage-9mm/), its fasteners, motor and
   pulley 35.3 mm toward the column. Leave the X idler and XZ chain in place.
   The two straight runs gain about 70.6 mm total. Measure with the replacement
   pulley, clamps and tensioner before cutting. The CAD belt is a routing
   reference. X still homes sensorlessly at the idler.
2. Check the 62.5 × 13 × 1.6 mm board envelope and connector. Load two thin
   DIN 562 M3 nuts (5.5 × 5.5 × 1.8 mm) into the back from the board side.
   Lay the cable in the side gate and close the keyed cover. [Nut seats](inside.png).
3. Feed the cable through the carrier’s open slot and seat the housing on the
   12° backrest. Fit both M3×10 screws on the bench. The nominal backrest gap
   is 0.12 mm. Screw tips have 0.8 mm clearance to the blind ends.
4. Load a **second pair** of thin M3 square nuts into the two rear slots at
   the top of the carrier. Leave the old motor block slots empty. Start both
   M3×16 screws through the chain base into the carrier. Check pickup and
   seating before tightening. Keep the tie passage below the nuts clear.
5. With the belt slack, place the open throat around both runs. Fit two
   M5×10 screws from below at X114 and X126, Y−59.976. The Ø5.5 mm bores
   have 4.5 mm seats. Use two 2020 nuts that fit on **12 mm centers**.
   Verify access, thread engagement and bottoming with the actual nuts.
6. Route the lead under the motor and up the rear rib. Thread a small tie
   through both slots and the transverse return. The [check](../../tools/checks/x_camera_sightlines.py)
   uses a Ø4.5 mm lead, 14 and 16 mm trial bends, a 3.3 × 1.4 mm band and a
   6.5 × 6.5 × 6 mm lock. It stops below the chain. Check real flexibility,
   connector access and space inside the loaded chain.
7. Verify X and Z motion, cable slack and belt tracking before powered use.
   The carrier clears the plate by 0.62 mm, the motor cage by 0.95 mm and
   the belt by 1.86 mm. At the motor end the duct is 1.74 mm away. The
   housing lies 19.53 mm outside the swept bed width. Confirm on the machine.

## Bambu Studio review

**Rejected.** With the spine down, the shoulder, beam foot and upper belt shelf
rely on painted supports. At Z21 and Z44.8 the slicer runs paths up to 26.78 mm
over support material. Disabling supports leaves the same geometry in place.
Rework the carrier in SolidCraft, then verify the new shelf starts, nut pockets
and tie return in a [support-free slice](../../AGENTS.md#design-every-printed-part-to-print-without-supports).

## Source and review files

| SolidCraft | Matching mesh | Orientation |
|---|---|---|
| **HOLD** [kevin-x-camera-mount.sc](kevin-x-camera-mount.sc) | **HOLD** [kevin-x-camera-mount.stl](kevin-x-camera-mount.stl) | Spine down failed review |
| **HOLD** [kevin-ov5640-cover.sc](kevin-ov5640-cover.sc) | **HOLD** [kevin-ov5640-cover.stl](kevin-ov5640-cover.stl) | Lens face down |
| **HOLD** [kevin-ov5640-back.sc](kevin-ov5640-back.sc) | **HOLD** [kevin-ov5640-back.stl](kevin-ov5640-back.stl) | Rear face down |

**HOLD** [Rejected A1 mini plate, for comparison only](kevin-ov5640-x-fixed-A1-mini.3mf).
[Geometry and hashes](../../tools/checks/results/2026-12-29-camera-x-assembly.txt)
and [slice notes](../../tools/checks/results/2026-12-29-camera-x-slice.txt).
The barrel, screws and nuts in the full model are hardware references.

The camera interface follows [Biny’s public-domain V-Minion housing](https://www.printables.com/model/763681-webcam-mount-for-v-minion),
after Slidr. The front carries the [Farhood Labs F](https://git.farh.net/farhoodlabs/logos/src/branch/main/alternates/f-side/farhood-labs-f-mark-mono.svg)
recessed 0.4 mm. The carrier and keyed housing are GPL-3.0.
