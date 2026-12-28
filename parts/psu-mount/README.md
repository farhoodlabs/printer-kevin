# UHP-350 power supply mount

> [!CAUTION]
> **PRINT HOLD — ALL PARTS. DO NOT PRINT.** Treat every design and variant as suspect.
> Extensive printability and hands-on assembly validation are outstanding. This overrides all
> earlier print advice, CAD checks, slicer results and reports of a part being fitted.
> [Individual holds and required tests](../README.md)

**HOLD. Both 50 mm arm reprints are in progress on Stuart (A1 mini).** The owner printed the
[earlier pair](../README.md#psu-print-history). The previous front cap was started and a stop
was advised. Its outcome is unknown. The owner started the matching front cap on Gru (P1S)
and now reports the recessed rear cap printing on Gru. The removable IEC panel is separate.
These new caps do not fit the old arms. Do not drill
out the printed arms to match. The new screw axes and nut pockets need different material
around them.

## Cap fastening hold

Both one-piece caps now use two front- or rear-facing **M3×16 socket heads**, each into a thin
**M3 DIN 562 square nut** seated in the matching arm. See [#57](https://git.farh.net/farhoodlabs/printer-kevin/issues/57).
This joint is independent of the four M3×8 screws holding the PSU to its arms.

| Joint dimension | Nominal mm |
|---|---|
| Screw X and Z | X −75.8, Z 20 and 46 |
| Head tunnel and shank | Ø6.6 and Ø3.4 |
| Stack under the head | 8.0 |
| Slot depth into the arm | 4.8 to 7.2 |
| Square nut | 5.5 × 5.5 × 1.8 |
| Screw reach into the arm | 8.0 |
| Projection through seated nut | 1.4 |
| Space to the end of the bore | 1.2 |
| Gap from tab to arm | 0.4 |

The nut slides in from the extrusion side. The flat stop sits 2.85 mm off-axis.
The two tabs cover the entries as the cap seats. The cap needs to come off to replace a nut.
The slots and counterbores use two 0.20 mm bridge steps. The [geometry check](../../tools/checks/results/2026-12-28-psu-caps.txt)
tests the approach from the open end, slide, stop, anti-rotation, retention, shank, head and
withdrawal path. Verify real tool access, clamping, bridge sag, tolerance and repeated removal.
The upper seat sample represents only a flange joint.

![One-piece caps, brackets, clearance and removal](preview.png)

## Files under review

All sizes are in mm in print orientation. The third dimension is the print height. The STLs already sit
on Z = 0. The PETG assumptions, first layers and short bridges need validation.

| Held design | Bed face | Size |
|---|---|---|
| **HOLD** [Front bracket](kevin-psu-bracket-front.stl) | Rear end with diagonal | 50 × 63.75 × 36 |
| **HOLD** [Rear bracket](kevin-psu-bracket-rear.stl) | Front end with diagonal | 50 × 63.75 × 25 |
| **HOLD** [Upper seat sample](kevin-psu-nut-sample.stl) | Cut end down, slot opening up | 7 × 11.6 × 10 |
| **HOLD** [Standard front cap](kevin-psu-front-cap.stl) | Flat front face, cavity up | 57.2 × 66.5 × 60.02 |
| **HOLD** [Short rear cap](kevin-psu-rear-cap.stl) | Flat IEC mounting face down, tabs up | 57.2 × 68.2 × 75 |
| **HOLD** [IEC panel](kevin-psu-iec-panel.stl) | Bevelled outside face down | 38 × 64 × 3.6 |

The standard cap has two recessed fixing holes and no camera holes. Its public STL is plain. The
[personal build](#personal-build) **also remains on HOLD** and cuts the Farhood Labs F-side mark **0.8 mm into** the front, leaving 2.4 mm
of the 3.2 mm wall underneath. The whole cap takes one filament. The mark faces the build plate and
nothing projects below it. The rear F is recessed 0.8 mm into the 3.8 mm former door side. Both caps are yellow PETG. The SolidCraft colour is
`#f2c40d`. Use black for the brackets. The bracket source and printer assembly show
grey with highlighted faces for inspection. The PSU review shows the black finish.
STL files carry geometry only, so select the filament in the slicer.

The [OV5640 camera](../riser-camera-mount/) mounts on the Z riser independently of the PSU.

## Fit and alignment

The frame follows [the case drawing](../../docs/frame-geometry.md). The bottom of the Y idler is Z = 0,
positive Y points forward and the extrusion's PSU side is X = −30. The STEP idler's front is at
Y = 128.024. The bracket faces and supply positions use the following nominal dimensions.

| Feature | Position or size |
|---|---|
| UHP-350 envelope | X −111 to −80, Y −129 to 91, Z 2.1 to 64.1 |
| Cap next to the Y idler | X −127.4 to −70.2, Y 68 to 128.024, Z 0 to 66.5 |
| M5 pairs on the two slot lines | Y 69.5 and −114.5, Z 15 and 45 |
| Supply M3 centres | Y 88 and −126, Z 9.9 and 56.3 |
| Supply fasteners | Four M3×8 socket heads through Ø3.4 bores into thin M3 DIN 562 square nuts |
| Cap joints at both ends | M3×16 on X −75.8 at Z 20 and 46. Both arms use square nuts. |
| Front cap side | Integral 3.8 mm wall, 5 mm return, 45° internal ramp, 7 mm exterior bevel |
| Rear cap and IEC support | Shell at Y −181 to −106. The panel is flush at −181. Lower edge at Z −1. |

The cap and idler start and finish at the same height. Their front faces line up with an 18 mm gap.
The PSU case itself sits 2.1 mm above the datum. Its inner face is **50 mm from the extrusion**,
including any thermal interfaces. The latest change moves the PSU and both caps outward 3 mm.
The earlier 47 mm arms are superseded. The hollow nose overlaps the supply by 23 mm. This
puts the supply 11.3 mm forward and 2.7 mm lower than the superseded solid-cap design.

Both brackets have a 4 × 4 diagonal between the lower and middle ribs on the end that prints first.
A 1.75 mm bevel trims the upper frame seat. The lower seat has an Ø11.2 mm
counterbore. The grip under each M5 head stays at 6 mm despite the wider frame pad.
The four Ø6.4 mm through holes match the printed pair. The SolidCraft bore and seat labels
now identify the M5 frame screws. This label correction leaves the print meshes unchanged.
The middle rib has 3 mm root fillets. The 15 mm lane from X −67.2 to −52.2 stays open above Z 33
for the bed accelerometer and its wire. The idler's 5 mm top bevel, lower bevel rising 10 over 13,
and tapered cheeks carry across to the cap. The screw-side relief is 3 mm deep to preserve the
upper fixing, the outer one 5 mm. Rounded lands enclose the relocated head tunnels.

### Square nut sample

**HOLD** for [#51](https://git.farh.net/farhoodlabs/printer-kevin/issues/51). The old upper hex
corners intersected the covers. The new slots take a **5.5 × 5.5 × 1.8 mm** square nut from the
open end. Each 6 × 2.4 mm slot flares to 7.2 × 2.9 over the outer 1.5 mm. The flat stop is
2.85 mm past the screw axis, giving 0.10 mm of travel past centre. A centred nut sits **0.25 mm**
inside the end face. A loose nut can slide out before the screw starts.

The sample is a section of the actual upper front seat. It keeps the bracket's build direction.
The 0.20 mm PETG slice with supports off estimated 0.62 g and about five minutes. The following
checks can be made on the existing arms with the actual hardware.

1. Verify the nut dimensions. Check that it slides in by hand, sits flat and comes back out.
2. Use a 2 mm spacer with a clearance hole to represent the supply flange on the flat outer face.
   Start the M3×8 through the spacer and the 2 mm plastic wall. Check that the nut stays square,
   the screw engages its full thickness and the tip stays about 1 mm inside the opposite face.
3. Lay a straightedge across the slot opening. Measure the gap to the nut and check again after
   loosening and tightening. Reject any proud corner, spinning nut, cracking or wall deformation.
   The sample cannot establish real cover clearance, long-term clamping or arm strength.

### Outstanding installation checks

- **DC leads ([#25](https://git.farh.net/farhoodlabs/printer-kevin/issues/25)).** Both cases receive
  24 V. The Pi's 5 V converter goes inside the front case. Allow for two pairs through the lower
  slot if the feeds split at the supply. Check the actual terminals, bend space, strain relief
  and both routes with the covers and feet installed. The earlier straight 9 × 9 mm bundle
  under the Y extrusion overlaps the front foot in the assembly model.
- **Power and heat (#23).** Kevin uses a UHP-350-24 on 120 VAC with printed brackets and no
  heat-spreading plate. The [Mean Well data sheet, pp. 2–3 and 6](https://www.meanwell.com/Upload/PDF/UHP-350%28R%29/UHP-350-spec.pdf#page=3)
  gives a 70% limit through 45 °C on the 110 VAC curve without a plate. That example leaves
  10.22 A total, or 2.72 A after the stated 7.5 A bed load. Confirm the applicable input
  curve, orientation, cooling and load before relying on any margin. The proposed
  [side-contact heat sink](../../docs/frame-geometry.md#heat-sink-trial) is an envelope check only.
  A 50 mm wide sink leaves no space for adhesive. No product or higher rating has been selected.
- **Y belt.** The owner confirms clearance at the M5 arm screws and the separate rear
  motor mount M6. The [printed and revised arms](../../docs/frame-geometry.md#y-belt-beside-the-psu)
  share the same frame screw locations. [#26](https://git.farh.net/farhoodlabs/printer-kevin/issues/26)
  was closed as a false positive. No countersink or arm reprint is required for the belt.
- **Y drag chain ([#65](https://git.farh.net/farhoodlabs/printer-kevin/issues/65)).**
  The [bed bracket](../y-chain/) comes closest at 39.21 mm from each reinforced arm.
  The estimated rear travel exceeds the ten-link reference's reach. Verify the installed
  count and loose cable exits separately from the drive belt and accelerometer lead.

## Proposed assembly sequence to validate

1. Fit each bracket to the extrusion with two M5 screws and T-nuts. The four M5 bearing seats are 6 mm thick.
   Use the Ø7 access holes in the supply plate before installing the PSU. The M5 pairs are 184 mm apart.
2. With both covers off, slide two thin M3 square nuts into the front bracket from the front and two
   into the rear bracket from the rear. Hold each in position until its screw engages.
3. Start all four M3×8 socket heads from the supply side through the 2 mm flange into the brackets.
   The model uses Ø5.5 × 3 heads without washers and a slim 2.5 mm key. The tip extends 2.2 mm
   past the clamped nut. Verify head seating, driver access and clearance to the actual terminals.
   Check the wire route through the lower 10 mm slot and both covers with the supply fastened.
4. With the supply isolated, approach each slot from the end of the arm with a nut edge-on
   between the arm and extrusion. Slide it toward the PSU to the stop. Hold it in place until
   the cap tabs cover the mouths. Align the two shanks and check that both M3×16 screws pick
   up their threads before tightening either. No washers are included in the stack.
5. For front terminal access, support the cap and remove both M3×16 screws. The supply screws
   stay engaged. Slide the complete cap 25 mm forward. Catch the loose nuts when the tabs clear.
   There is no rail. Verify the lead bends through removal and refitting.
6. With power disconnected, test the snap-in inlet in the separate panel first. Both clips
   must engage fully. Check the harness, insulation and strain relief before seating the panel.
   The two diagonal screws release the panel and inlet together. Support them during withdrawal.
   The cap and PSU stay attached. Do not pull on leads or work on an energized supply.

### Short rear housing

The [rear SolidCraft file](kevin-uhp350-rear.sc) has two bodies. The yellow panel follows the
housing bevel with a nominal 0.35 mm seam along the flats and a 0.38 mm edge bevel. It sits
flush in a 3.6 mm recess. The inlet clips are accessible with the panel removed. The original
black surround, four insert pockets and side door are retired. The personal version has the
recessed Farhood Labs mark on the former door side.

The two diagonal seats take **M3×8 button heads** with a nominal 5.7 mm diameter and 1.65 mm
head height. The Ø6.3 × 1.8 mm counterbores leave a 1.8 mm bearing wall. Two proposed M3 inserts
use Ø4.2 × 6.5 mm pilots. The nominal screw reaches 6.2 mm into the housing. Confirm the real
insert maker's bore, pilot depth, installed height and screw length. There is only 0.3 mm of
nominal tip clearance. For the rear housing, use normal automatic supports on the build plate only
under the panel seat. The [Bambu Studio slices](../../tools/checks/results/2026-12-28-psu-bambu.txt)
add about 2.2 g. Check the seat for sag and remove any support before installing inserts.
The separate yellow panel slices outside face down without supports.

The [parent design](https://www.printables.com/model/189270-ratrig-v-minion-untethered-mod)
names the [Adam Tech IEC-GS-1-100](https://www.rxelectronics.pt/datasheet/e6/iec-gs-1-100.pdf).
The new panel uses a 27.9 × 47.2 mm R2 opening and a 1 mm lip. It seats the reference 3 mm
flange at Y−181.0. The 52 mm shell extension places the flat inlet face **55 mm from the PSU**,
20 mm closer than the original arrangement. The 30.5 mm reference depth leaves 24.5 mm past
the bare tabs. The owner's 53 mm wired allowance leaves 2 mm nominal. The owner sets the
wire length. The [depth check](../../tools/checks/results/2026-12-28-iec-seat.txt) cannot
establish physical snap fit, insulation clearance or connected lead bends.

At the end facing the middle of the PSU a full-height 5 mm return and 45° internal ramp
close the former 12.6 mm channel. The nominal side gap is 0.8 mm over the PSU envelope.
The shell still overlaps the last 23 mm of the supply.

### One-piece removable cap

The public and personal versions use [the same SolidCraft source](kevin-uhp350-cap.sc). The continuous wall
and 45° inner ramp replace the 1.27 mm corner of the old door. The section measures
about 9.4 mm normal to the unchanged 7 × 7 mm bevel, between the top and bottom edge bands.
The four M3×10 side screws and separate front panel are retired. The rear shell also has no side door. See [#60](https://git.farh.net/farhoodlabs/printer-kevin/issues/60).

At +25 mm each of the four Ø8 mm terminal tool gauges has 3.75 mm of clearance.
The closed cap blocks outward slip of the flange nuts. The front M3×8 screws
retain them during removal. The flange relief leaves 0.34 mm minimum clearance to
the nominal supply envelope, and the centred nuts have 0.25 mm. The checks include
80 mm of withdrawal with four straight Ø4.5 mm lead gauges. Confirm actual bends,
strain relief, terminal insulation, cooling, flange fit and repeated screw use on the machine.

Print orientation is face down, cavity up. Check the counterbore shoulders, through holes
and the bridge over the private mark. [Bambu Studio checks](../../tools/checks/results/2026-12-28-removable-cap.txt)
cover an earlier revision. See the [new slice record](../../tools/checks/results/2026-12-28-psu-bambu.txt).

## Regenerate

Use `solidcraft-cli` and Python with numpy, trimesh, shapely and manifold3d from the repository
root. The preview also uses Pillow 10.1 or later. The arm model uses the PsuGap parameter.
The SolidCraft part files share a local PSU datum at X−77. The build applies −3 mm in X
to the installed parts for the current 50 mm reach. The [full assembly](../../cad/) also
applies X −0.032136873 and Z −0.048833795 mm to match the STEP datum.
Print orientation is independent of placement. Edit the pockets in
[the bracket design](kevin-uhp350-reinforced.sc). The saved view `UHP | Thin square nut` shows
the upper front slot. [brackets.py](brackets.py) exports both bodies and enables the suppressed
`UHP sample - front upper seat` feature in a temporary session for the sample. It also exports the
[front](kevin-uhp350-cap.sc) and [rear](kevin-uhp350-rear.sc) caps. [endcap.py](endcap.py) supplies the optional local marks. [build.py](build.py) handles the print rotations.

```sh
python parts/psu-mount/build.py out/psu-mount-build parts/psu-mount/ratrig-y_idler.stl
python tools/checks/psu_mount.py out/psu-mount-build
python tools/checks/psu_back_cover.py out/psu-mount-build
python parts/psu-mount/preview.py out/psu-mount-build out/preview.png
python tools/verify.py out
```

All `kevin-psu-*.stl` files are on hold. The `assembled-*.stl` files, `ref-*.stl` and `ref.pkl` are
for modelling and checks. Use a separate output directory, then copy the public print STLs and preview
here when updating the design. The [rear fit check](../../tools/checks/) uses both generated bodies.

### Personal build

Use the one-colour SVG from `alternates/f-side/farhood-labs-f-mark-mono.svg` in the Farhood Labs
logos repository. Keep the source and this output outside the public tree. The script uses the closed
M/L/Z polygons and the even-odd fill of that specific SVG. The imprint is 30.4 mm square. The terminal
prompt remains flush. Check that the prompt sticks to the plate and that the solid layer over the
recess bridges cleanly. The optional `--solidcraft` switch writes `placed-*.stl` at the full STEP
assembly coordinates. For a mesh comparison, hide the corresponding linked components
and insert the placed meshes at identity in a separate copy. Keep the original links intact.

```sh
python parts/psu-mount/build.py ../kevin-personal parts/psu-mount/ratrig-y_idler.stl --logo-svg ../farhood-labs-f-mark-mono.svg --solidcraft
python tools/checks/psu_mount.py ../kevin-personal
```

## Evidence and limits

See the [square nut and supply checks](../../tools/checks/results/2026-12-28-psu-hardware.txt),
[current cap checks](../../tools/checks/results/2026-12-28-psu-caps.txt),
[IEC panel checks](../../tools/checks/results/2026-12-28-iec-seat.txt) and
[decision record](../../docs/decisions.md#power-supply-mount). Frame and bed checks use envelopes.
The actual accelerometer position, wiring bends, fastener lengths on the machine, material creep,
and vibration remain unverified.

## Credits

The front cap uses the facets of Rat Rig's `PP000044-y_idler_V01_20230628.stl`.
It and the unchanged [idler reference](ratrig-y_idler.stl) carry
[CC BY-NC-SA 4.0](LICENSE-CC-BY-NC-SA-4.0), © Rat Rig. The brackets, new one-piece rear shell and scripts are original work under [GPL-3.0](../../LICENSE).
Aldoale's CC BY-ND files and the personal logo source stay outside this repository.
