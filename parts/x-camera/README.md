# Fixed OV5640 on the X beam

**PRINT HOLD — ALL PARTS.** The saddle, horizontal front and keyed back are unprinted.
The earlier riser bracket and insert shells printed successfully. They have been retired.
The real 160° module has yet to be measured. [Fit record #54](https://git.farh.net/farhoodlabs/printer-kevin/issues/54).

[![Complete Kevin with the camera at the motor end](on-kevin.png)](../../cad/kevin-printer.sc)

| Lens and recessed F | Rear and open wire entry |
|---|---|
| ![Fixed lens angle and front cover](lens.png) | ![Saddle spine and cable gate](rear.png) |
| ![M5 seats beside the motor](seats.png) | ![Motor and chain clearance](motor.png) |
| Beam screws from below | Existing motor block and chain |
| ![Top tie-down on the way to the XZ chain joint](tie.png) | ![Two chamfered feed slots](feed.png) |
| Lead runs over the neck | One tie passes through both slots |

## Placement and view

The fixed saddle rides the X beam in Z, between the motor block and end cap.
The motor, belt, X idler and chain stay in their existing positions. The 37.2 mm gap
accepts the foot with two M5 holes on 18 mm centers. The underside tapers to clear
both M3 heads on the carriage plate. The closest gap to that plate is 0.52 mm.
Check that gap before moving Z. Three shallow panels with sloped roofs and diagonal
ribs follow the faceted rear edge. The top stays flat for printing.

The lens gauge is at X180 Y−125 Z197.2 in the saved assembly, 19.5 mm above
the nozzle. The optical axis points across the bed, 14° toward the front and
22° below horizontal. The housing seats on an angled backrest with 0.12 mm
nominal gap. The two screws clamp the housing after it is seated.

The gauge assumes a 10 mm barrel that projects 5 mm beyond the cover. The
lens throat is 10.75 mm and the board sits 3.5 mm behind the face. Measure
the widest part of the lens that has to pass through the throat and the barrel
height above the board before printing. A wider lens hood may prevent assembly.

With the assumed 160° diagonal equidistant lens and uncropped landscape 4∶3
image, the available field is 128° × 96°. At nominal projection, the sheet
sweep needs about 113° × 36° at the first layer and 90° × 86° at Z180.
The [sightline check](../../tools/checks/results/2026-12-29-camera-x-rays.txt)
samples 185 nozzle positions at each of 11 barrel projections from flush to
10 mm proud. The nozzle lip and point below it clear the tested geometry.
Actual image orientation, focus, distortion, cropping, print occlusion and
the moving cable are unknown.

## Bench assembly

1. Test the 62.5 × 13 × 1.6 mm board envelope and connector against the module.
   The front nest is 63.3 × 13.3 mm. The trial wire diameter is 4.5 mm.
2. Seat two thin DIN 562 M3 nuts (5.5 × 5.5 × 1.8 mm) in the back from
   the board side. Lay the lead into the side gate and close the keyed cover.
   [View the nut seats](inside.png).
3. Feed the lead through the saddle’s open 7 mm channel and seat the back against
   the slope. Fit both M3×10 socket heads on the bench. The X end cap blocks
   straight access to the forward screw after installation. The screws extend
   1.5 mm past the nuts with 0.8 mm nominal clearance to the blind ends.
4. Fit two M5×10 socket heads from below into compatible 2020 slot nuts.
   The Ø5.5 mm passages have 4.5 mm seats. Verify engagement and bottoming
   with the real nuts. A closed extrusion end may require roll-in nuts.
5. With the beam raised to Z80, lay the wire above the neck toward the XZ joint.
   Thread one 2.5 mm tie down the inboard slot, underneath the neck and back up
   beside the yellow cap. Keep the lock on the motor side. Leave enough slack
   at the outlet to avoid pulling on the board. Trim the tail before lowering Z.
6. Confirm clearance to both carriage screws and the Z drive at the bottom
   of travel. Check the cable loop through full Z travel before powered use.
   Recheck visibility with a live feed.

Both slots measure 4.6 × 2.0 mm with 0.45 mm chamfers on both faces and a
4.7 mm strip of plastic between them. The clearance check uses a 3.8 × 1.4 mm
threading gauge, an inboard lock envelope of 6.5 × 6.5 × 5.6 mm and a trial
Ø4.5 mm wire looping back over the saddle. The first bend has an 11.2 mm
radius in plan. The gauge ends outside the XZ joint. Check the actual lead's
minimum bend radius, plug and spare room inside the loaded chain. The gauges
are in the [clearance check](../../tools/checks/x_camera_sightlines.py).

## Source and review files

| SolidCraft | Matching mesh | Orientation |
|---|---|---|
| **HOLD** [kevin-x-camera-mount.sc](kevin-x-camera-mount.sc) | **HOLD** [kevin-x-camera-mount.stl](kevin-x-camera-mount.stl) | Beam face down |
| **HOLD** [kevin-ov5640-cover.sc](kevin-ov5640-cover.sc) | **HOLD** [kevin-ov5640-cover.stl](kevin-ov5640-cover.stl) | Lens face down |
| **HOLD** [kevin-ov5640-back.sc](kevin-ov5640-back.sc) | **HOLD** [kevin-ov5640-back.stl](kevin-ov5640-back.stl) | Rear face down |

**HOLD** [Bambu Studio A1 mini review plate](kevin-ov5640-x-fixed-A1-mini.3mf).
[Geometry and hashes](../../tools/checks/results/2026-12-29-camera-x-assembly.txt)
and [slice notes](../../tools/checks/results/2026-12-29-camera-x-slice.txt).
The barrel, screws and nuts in the full model are hardware references.

The camera interface follows [Biny’s public-domain V-Minion housing](https://www.printables.com/model/763681-webcam-mount-for-v-minion),
after Slidr. The front carries the [Farhood Labs F](https://git.farh.net/farhoodlabs/logos/src/branch/main/alternates/f-side/farhood-labs-f-mark-mono.svg)
recessed 0.4 mm. The saddle and keyed housing are GPL-3.0.
