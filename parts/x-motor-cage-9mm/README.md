# 9 mm X motor block with the ZX chain attachment

**2026-12-29 · Printed on Gru (P1S).** The owner confirmed the X motor block and idler both came out well. Hardware fit and belt tracking are still open. The exact P1S plate was not recorded.

> [!CAUTION]
> **PRINT HOLD — ALL PARTS. DO NOT PRINT.** Physical fit and the replacement pulley are unverified.

**HOLD** [`kevin-x-motor-cage-9mm.stl`](kevin-x-motor-cage-9mm.stl) · [Linked SolidCraft source](kevin-x-motor-cage-9mm.sc)

[Kevin installed](../x-idler-9mm/x-whole.png) · [Motor and chain fitted](installed.png) · [Nut entries](chain-nuts.png)

![Stock 9 mm block on the beam with the motor and chain base hidden to expose the mounting seats](preview.png)

## What changed on December 29

The beam, rail and three M5 screws locate the original 9 mm block. The previous assembly
placed it 3 mm too far forward. Kevin now seats the motor on the rear face, 3 mm
farther back. The chain base stays in its original location. The old endstop plate
and its screws are hidden together. No upstream part was edited.

The [SolidCraft model](kevin-x-motor-cage-9mm.sc) starts with the original cage mesh.
Only the chain attachment changes the printed shape.

- Two Ø3.4 mm holes are 16 mm apart and **7.636 mm from the motor face**.
- Two rear-loading slots are 5.8 mm wide, 3 mm tall and 10.536 mm deep.
- Two local 0.5 mm pads bring the deck up to the rear lip under the chain base.

Slide two thin M3 square nuts (5.5 × 5.5 × 1.8 mm) in from the motor side
**before the motor goes on**. Start both M3×16 screws through the chain base
to locate the nuts. Check seating before the motor closes the entries.
The screw ends have 1.7 mm spare and the slots retain at least 1.5 mm of plastic.

## Fit and slicing

The [installed checks](../../tools/checks/results/2026-12-29-x-drive.txt) cover the
beam, rail, motor face, shaft, chain base, nut paths and 9 mm belt. Belt clearance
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
