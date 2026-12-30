# 9 mm X motor block over the Z rail

**[Gru · four M5 screws · chain mount removed](kevin-x-motor-cage-9mm-4xM5-clean-P1S.3mf) · FIT PRINT ONLY**

Use **`4xM5-clean`**. The two small holes beside the center opening are gone.
The opening itself is part of the original motor cage. Check for two recessed
M5 heads above the beam and two below. The previous four-screw plate has the
same 42 × 42 × 49 mm envelope. Start from the linked project in Bambu Studio.

| On Kevin | Both upper seats |
|---|---|
| [![Complete printer](whole.png)](../../cad/kevin-printer.sc) | [![Two M5 heads in the restored wall](installed.png)](rail-end.png) |
| Rail end and motor screw access | Motor face down on the plate |
| ![Full upper wall beside the rail](rail-end.png) | ![Four beam screws in two opposing walls](preview.png) |

The [SolidCraft block](kevin-x-motor-cage-9mm.sc) fills the old MGN12 recess with an
11 mm upper wall and continues the 4 mm corner bevel. The rail ends before the block.
The top screws are 13.5 mm apart, the bottom pair 15 mm. Shifting the new upper hole
1.5 mm toward the center leaves 1.995 mm between its head recess and the motor screw
passage. The Ø5.3 mm hole has a Ø9 mm recess 6.5 mm deep and a 4.5 mm seat.
Select **9 mm X | Clean motor deck** in the [assembly](../../cad/kevin-printer.sc).

**PRINT HOLD — ALL OTHER FILES.** No print or physical fit confirmed for this revision.
**HOLD** [Verification mesh](kevin-x-motor-cage-9mm-4xM5-clean.stl).
The December 29 print had the [old rail stop](superseded.png). The intermediate
three-screw mesh (`611084a70e14`) and four-screw mesh with chain holes
(`065ec50567c9`) are superseded.

## Fit and assembly

1. Use **four M5×10 socket heads and four M5 slot nuts for 2020**, one more of
   each than before. From the open motor end, load two nuts per slot, inboard
   first. Leave the end cap off until the nuts are in. The upper pair have
   3.5 mm between them and the lower pair 5 mm.
2. Slide the block onto the beam. Position the motor axis over Z, 35.3 mm from
   its former position. Start all four screws loosely, check the faces seat
   flat and tighten with a 4 mm hex key.
   Only the [XZ carrier](../x-camera/) holds the chain with two M3×16 screws and thin square nuts.
3. Check the replacement pulley and set screw access before fitting the motor.
   The CAD pulley is still the original reference. The two straight runs gain
   about 70.6 mm total. Measure before cutting the belt. Verify pulley alignment,
   tracking and sensorless travel at the idler. [#76](https://git.farh.net/farhoodlabs/printer-kevin/issues/76)
   stays open for the physical checks.

The [drive check](../../tools/checks/results/2026-12-30-x-clean.txt) tests the upper wall,
mounting hardware, key access and slot entry. It compares the two former
chain mounts against the original solid to detect screw holes, buried nut slots
and raised pads. The modeled belt clears by 1.65 mm.
The [assembly audit](../../tools/checks/results/2026-12-30-x-clean-cad.txt) compares
the installed surfaces to the STL in both directions and all 36,868 triangles in
the Bambu Studio project. The maximum sampled surface difference is 0.00384 mm.

## Bambu Studio

Gru P1S, 0.4 mm nozzle, Inland Yellow with Generic PETG, motor face down.
0.20 mm layers, four walls, 35% gyroid, 10° infill direction, supports off.
Estimated **1 h 47 min, 39.79 g**.
The first layer has one footprint. The old layer 54 nut-slot bridges are gone.
The longest spans are 6 mm along X at 96 and 6 mm along Y at 131. At the new screw hole,
layers 208 and 217 lay the inner walls before the overhang perimeters.
Layers 209 and 218 bridge 1.75 mm and 2.65 mm along X with material at both ends.

## Source

[Dan Cernogorsky's 9 mm X belt mod](https://www.printables.com/model/297798-ratrig-v-minion-9mm-x-belt-mod),
after Rat Rig's V-Minion and EVA 3, under [CC BY-NC-SA 4.0](LICENSE-CC-BY-NC-SA-4.0).
`x_motor_cage-9mm-dan-cernogorsky.stl` is the unmodified source converted from 3MF.
`build.py` exports the SolidCraft part and places the meshes for checking and slicing.
