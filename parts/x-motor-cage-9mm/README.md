# 9 mm X motor block over the Z rail

**2026-12-29 · Printed on Gru (P1S).** The owner confirmed the X motor block and idler both came out well. Hardware fit and belt tracking are still open. The exact P1S plate was not recorded.

> [!CAUTION]
> **PRINT HOLD — ALL PARTS. DO NOT PRINT.** Physical fit and the replacement pulley are unverified.

**HOLD** [`kevin-x-motor-cage-9mm.stl`](kevin-x-motor-cage-9mm.stl) · [Linked SolidCraft source](kevin-x-motor-cage-9mm.sc)

[Kevin installed](../x-idler-9mm/x-whole.png) · [Shifted motor and camera](installed.png) · [Chain attachment](../x-camera/tie.png)

## Motor and chain placement

The [current assembly](../../cad/kevin-printer.sc) uses the printed block unchanged.
Slide it 35.3 mm toward the column with the motor, pulley, three M5 screws and
their slot nuts. The shaft sits at X159.97. The beam locates the block. The
X rail now ends inboard of it. Leave the old M3 slots empty.

The [OV5640 carrier](../x-camera/) holds the XZ joint where it was. Load its
two thin M3 square nuts from the rear and use the original M3×16 screws.
The straight belt runs gain about 70.6 mm total. Measure the belt with the
actual pulley and tensioner before cutting. The idler and sensorless home
remain unchanged.

## Original block geometry

The [SolidCraft model](kevin-x-motor-cage-9mm.sc) retains the two unused holes
and [nut entries](chain-nuts.png) from the previous mounting position. The
Ø3.4 mm holes are 16 mm apart and 7.636 mm from the motor face. The rear-loading
slots are 5.8 × 3 mm and 10.536 mm deep. Two 0.5 mm pads bring the deck up
to the rear lip. [Original block in isolation](preview.png).

## Fit and slicing

The [installed checks](../../tools/checks/results/2026-12-29-x-camera-drive.txt) cover the
beam, rail, motor face, shaft, carrier, chain base and 9 mm belt. Belt clearance
is 1.65 mm. The wider drive pulley, set screw access and physical fit remain open
in [#76](https://git.farh.net/farhoodlabs/printer-kevin/issues/76).
Kevin still has the original motor pulley as a reference.

The file sits motor face down, 42 × 48 × 49 mm. In Bambu Studio the two
slot roofs bridge 3 mm at Z 10.8 with supported endpoints. The stock 6 mm
spans higher up are unchanged. For the reviewed A1 mini settings the estimate
is 2 h 02 min and 36.77 g. Use the repository file with SHA-256
`838d7b83dd53fa04d8d20757a5561384fced0d4f21c13f89a9f83a4ab4be72ed`.
The older v1 download predates this correction.

## Source

[Dan Cernogorsky's 9 mm X belt mod](https://www.printables.com/model/297798-ratrig-v-minion-9mm-x-belt-mod),
after Rat Rig's V-Minion and EVA 3, under [CC BY-NC-SA 4.0](LICENSE-CC-BY-NC-SA-4.0).
`x_motor_cage-9mm-dan-cernogorsky.stl` is the unmodified source converted from 3MF.
`build.py` exports the SolidCraft part and places the meshes for checking and slicing.
