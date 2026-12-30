# 9 mm X motor block over the Z rail

**[Gru · motor block without the rail stop](kevin-x-motor-cage-9mm-no-stop-P1S.3mf) · FIT PRINT ONLY**

Check the size in Bambu Studio. This revision measures **42 × 42 × 49 mm**.
The 42 × 48 × 49 mm block printed December 29 has the old stop.

| On Kevin | Installed at the top M5 screw |
|---|---|
| [![Complete printer](whole.png)](../../cad/kevin-printer.sc) | [![New deck beside the rail](installed.png)](rail-end.png) |
| Superseded block with stop | Current block in print orientation |
| ![Old projection and lip](superseded.png) | ![Open shoulder](preview.png) |

The [SolidCraft part](kevin-x-motor-cage-9mm.sc) removes the 6 mm projection
and the 8 mm wide lip beneath it. The existing 45° shoulder continues to the
M5 mounting boss. The printed part loses 1,682.15 mm³ in this region. No
material changed outside it. Select **9 mm X | Rail stop removed** in the
[full assembly](../../cad/kevin-printer.sc).

**PRINT HOLD — ALL OTHER FILES.** The replacement has no confirmed print or fit.
**HOLD** [Verification mesh](kevin-x-motor-cage-9mm-no-stop.stl). The earlier
mesh `838d7b83dd53` is superseded. The uploaded plate for the earlier print is unknown.

## Fit and assembly

1. Position the block on the 2020 beam with the motor 35.3 mm toward the column
   from its old location. Keep the idler and sensorless home unchanged. Check
   all three M5×10 screws start in their slot nuts and the block seats flat.
2. Check the replacement pulley and set screw access before fitting the motor.
   The CAD pulley is the original reference. The new belt route adds about
   70.6 mm across the two straight runs. Check the actual length before cutting.
3. Leave the two M3 holes on the block empty in this layout. The [XZ carrier](../x-camera/)
   supports the chain base in its original position with two thin square nuts
   and M3×16 screws. The [old mounting slots](chain-nuts.png) remain on the block.

The [drive check](../../tools/checks/results/2026-12-30-x-no-stop.txt) rejects
the original block and checks the replacement against the beam, rail, motor,
chain, carrier, screws and routed belt. The belt clears by 1.65 mm in CAD.
Physical fit, pulley alignment and tracking remain open in
[#76](https://git.farh.net/farhoodlabs/printer-kevin/issues/76).

## Bambu Studio

Motor face down, Gru P1S, 0.4 mm nozzle, Inland Yellow with Generic PETG,
0.20 mm layers, four walls, 35% gyroid, no supports. Estimated **1 h 42 min, 37.06 g**.
The slot roofs bridge 3 mm on layer 54. The two higher bridge levels cross 6 mm
on layers 96 and 131. The [assembly audit](../../tools/checks/results/2026-12-30-x-no-stop-cad.txt)
compares the full installed surfaces and the 16,676 triangles in the saved project.

## Source

[Dan Cernogorsky's 9 mm X belt mod](https://www.printables.com/model/297798-ratrig-v-minion-9mm-x-belt-mod),
after Rat Rig's V-Minion and EVA 3, under [CC BY-NC-SA 4.0](LICENSE-CC-BY-NC-SA-4.0).
`x_motor_cage-9mm-dan-cernogorsky.stl` is the unmodified source converted from 3MF.
`build.py` exports the SolidCraft part and places the meshes for checking and slicing.
