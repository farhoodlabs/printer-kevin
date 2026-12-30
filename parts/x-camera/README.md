# OV5640 and XZ chain carrier

**[Stuart · housing only · first fit](kevin-ov5640-housing-A1-mini.3mf)** · One cover and one back. Black PETG, textured PEI, 0.4 mm nozzle. **50 min 38 s, 13.81 g.** [Fit order](#housing-fit) · [Slice and geometry checks](../../tools/checks/results/2026-12-30-camera-housing-stuart.txt)

**[Stuart · mount only · first fit](kevin-x-camera-mount-A1-mini.3mf)** · Black PETG, 0.4 mm nozzle, textured PEI. **1 h 36 min, 30.34 g.**

**PRINT HOLD — ALL OTHER FILES.** Use the two reviewed projects as saved. The three-object project is retired.

Kevin’s [full assembly](../../cad/kevin-printer.sc) now places
the X motor over the Z rail. The black carrier supports the existing chain joint and
fixes the lens **8 mm above the nozzle, 12° down and 21° toward the front**.
The owner started both revised shells on Stuart on December 30. Completion, fit and the separate carrier print are unconfirmed. The earlier riser
housing fit the real module with its cable plugged in. [Fit record #54](https://github.com/farhoodlabs/printer-kevin/issues/54).

[![Carrier and closed housing](module.png)](kevin-x-camera-mount.sc)

| On Kevin | Mounting details |
|---|---|
| [![Whole printer](on-kevin.png)](../../cad/kevin-printer.sc) | ![Lens, duct and shifted motor](lens.png) |
| ![Closed housing from the bed](closed.png) | ![PCB seat, wire outlet and recessed screws](inside.png) |
| ![M5 beam screws](seats.png) | ![Rear rib and cable outlet](rear.png) |
| ![Chain base, nut entries and tie slots](tie.png) | ![Tie return and nut slots](feed.png) |

## Framing

![Simulated view at first layer and Z60](framing.png)

The nominal front of the lens is X108 Y−102 Z185.7 in the saved assembly.
The Ø10 mm barrel gauge projects 5 mm beyond the 10.75 mm throat. The board gauge runs
from 5 to 6 mm behind the front face. Verify lens diameter, projection, focus and image rotation.

The [ray check](../../tools/checks/results/2026-12-29-camera-x-rays.txt) assumes
an uncropped landscape 4∶3 sensor and a 160° diagonal equidistant fisheye. The
lip and extrusion point clear the modeled hardware at all 185 X samples for
0–10 mm of projection. With 5 mm projection the centered bed fits through Z38.
The near edge starts to leave the frame around Z39. About 1.3% of the sheet
grid falls outside the frame at Z60, 4.9% at Z90 and 27% at Z180. A print,
wiring, optical crop or the moving chain can obscure the view.

## Housing fit

![Bambu Studio plate with the cover face down and the back open side up](housing-plate.png)

The older printed tray is the fit reference. The back restores its 9.2 mm wide,
1 mm deep recess. The plug pocket extends 4.1 mm beyond the nominal board end.
Both halves have relief for the lead to turn toward the back, clear of the end nut.

1. Dry-fit the PCB in the back with the cable connected. The connector belongs at
   the open end of the seat. The board should lie flat without rocking on a component.
2. Lay the individual leads around the end into the rear outlet. Bring the cover on
   straight. Check the lens clears the bevel and the seam closes by hand. Stop if
   the plug lifts, the wires pinch or the PCB moves when the cable flexes.
3. For installation, remove the board, fasten the empty back to the carrier first
   and load the thin square nuts from inside. Refit the board and cable. The end screws
   should hold an already closed seam. Check for play and verify the image before routing the harness.

## Carrier fit on Stuart

1. Dry-fit the carrier without the housing or inserts. With the motor end open, slide
   the two carrier nuts into the lower slot **before** the motor block nuts, inboard
   first. The 10 mm long M5 nuts for 2020 have a 2 mm gap at the 12 mm spacing.
2. On the bench, load two thin DIN 562 M3 square nuts (5.5 × 5.5 × 1.8 mm)
   from the rear. Start the two M3×16 screws through the XZ chain base.
   Check the tie passes through both feeds and the return.
3. With the belt slack, place the open throat around both runs. Fasten the
   carrier from below with two M5×10 socket screws. Check seating, thread
   pickup, belt clearance and travel by hand with power off. Leave both camera
   pilots empty until the actual insert dimensions have been confirmed.

## Final installation and fit checks

1. Move the [four-screw motor block](../x-motor-cage-9mm/), its fasteners, motor and
   pulley 35.3 mm toward the column. Leave the X idler and XZ chain in place.
   The two straight runs gain about 70.6 mm total. Measure with the replacement
   pulley, clamps and tensioner before cutting. The CAD belt is a routing
   reference. X still homes sensorlessly at the idler.
2. The trial PCB is 62.5 × 9 × 1 mm. These are estimates from the earlier housing
   and ruler photos. The [two screw heads](inside.png) sit 2.4 mm below the board
   in Ø6.4 mm counterbores. Check that rear components clear the seat and screws.
3. Fit two M3 heat-set inserts flush in the inclined carrier face. The blind
   pilot holes are Ø4.2 × 6.25 mm, on 12 mm centers. Check the insert supplier’s
   pilot and depth before fitting inserts. The design
   assumes 5 mm length. The motor
   side is the bed face and the wire turns along the other side, leaving no
   straight nut entry there. These are the only inserts on the camera.
4. On the bench, seat the empty back directly against the carrier and fit two
   M3×8 socket screws through its 2.8 mm lands. They extend 5.2 mm into the
   carrier with 1.05 mm to the pilot bottoms. Insert two thin DIN 562 M3 nuts
   (5.5 × 5.5 × 1.8 mm) into the back from the board side. Fit the board,
   lay the wire in the side gate, close the cover and use two more M3×8 screws
   in its ends. The 0.75 mm integral washers leave 1.1 mm at the blind ends.
   The screws reach 1.2 mm past the nuts nominally.
5. Load a **second pair** of thin M3 square nuts into the two rear slots at
   the top of the carrier. The motor block has no chain slots. Start both
   M3×16 screws through the chain base into the carrier. Check pickup and
   seating before tightening. Keep the tie passage below the nuts clear.
6. With the belt slack, place the open throat around both runs. Fit two
   M5×10 screws from below at X114 and X126, Y−59.976. The Ø5.5 mm bores
   have 4.5 mm seats. Use two 2020 nuts that fit on **12 mm centers**.
   Verify access, thread engagement and bottoming with the actual nuts.
7. Route the lead under the motor and up the rear rib. Thread a small tie
   through both slots and the transverse return. The [check](../../tools/checks/x_camera_sightlines.py)
   uses a Ø4.5 mm lead, 14 and 16 mm trial bends, a 3.3 × 1.4 mm band and a
   6.5 × 6.5 × 6 mm lock. It stops below the chain. Check real flexibility,
   connector access and space inside the loaded chain.
8. Verify X and Z motion, cable slack and belt tracking before powered use.
   The carrier clears the plate by 0.62 mm, the motor cage by 1.37 mm and
   the belt by 1.86 mm. At the motor end the duct is 1.74 mm away. The
   housing lies 19.53 mm outside the swept bed width. Confirm on the machine.

## Bambu Studio review

![Carrier on its motor-side print face](printed.png)

The broad motor-side face lies flat. Each layer follows the C-shaped belt opening.
The housing attaches directly to the angled pad. The shoulders, long spine and
end ears of the upright version are gone. Both M5 holes have peaked roofs.

The [one-object plate for Stuart](kevin-x-camera-mount-A1-mini.3mf) uses 0.20 mm
layers, four walls and 40% gyroid at 0° with supports off. The 151-layer slice
has one first-layer footprint of about 1,648 mm². Both ends of all 44 bridge
runs contact earlier material at nominal extrusion widths. The longest span
is 4.60 mm across the tie feeds. The chain nut roofs span 2.52 mm and the
M5 head recesses span 4.26 mm. [Slice and hardware checks](../../tools/checks/results/2026-12-30-camera-stuart.txt).

The [housing plate](kevin-ov5640-housing-A1-mini.3mf) uses the same settings.
The cover prints lens face down and the back rests on its flat outer face.
The 71 layers have 31 bridge runs. Both ends of each contact earlier material at
nominal line width. The longest span is 7.63 mm over the recessed F on layer 3.
The longest elsewhere is 2.14 mm. Inspect the mark, wire opening and nut slots.
[Toolpaths and fit checks](../../tools/checks/results/2026-12-30-camera-housing-stuart.txt).

## Source and review files

| SolidCraft | Matching mesh | Orientation |
|---|---|---|
| **HOLD** [kevin-x-camera-mount.sc](kevin-x-camera-mount.sc) | **HOLD** [kevin-x-camera-mount.stl](kevin-x-camera-mount.stl) | Flat motor side down |
| **HOLD** [kevin-ov5640-cover.sc](kevin-ov5640-cover.sc) | **HOLD** [kevin-ov5640-cover.stl](kevin-ov5640-cover.stl) | Lens face down |
| **HOLD** [kevin-ov5640-back.sc](kevin-ov5640-back.sc) | **HOLD** [kevin-ov5640-back.stl](kevin-ov5640-back.stl) | Rear face down |

The barrel, screws and nuts in the full model are hardware references. The board,
plug and wire are clearance checks in [x_camera.py](../../tools/checks/x_camera.py).
Use the saved SolidCraft view `OV5640 | Closed housing from bed` for the installed cover.

The camera interface follows [Biny’s public-domain V-Minion housing](https://www.printables.com/model/763681-webcam-mount-for-v-minion),
after Slidr. The front carries the [Farhood Labs F](https://git.farh.net/farhoodlabs/logos/src/branch/main/alternates/f-side/farhood-labs-f-mark-mono.svg)
recessed 0.4 mm. The carrier and keyed housing are GPL-3.0.
