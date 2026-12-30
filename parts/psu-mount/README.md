# UHP-350 power supply mount

> [!CAUTION]
> **PRINT HOLD — ALL OTHER FILES.** The rear shell and M5 arm projects have individual reviews.
> Extensive printability and hands-on assembly validation are outstanding. This overrides all
> earlier print advice, CAD checks, slicer results and reports of a part being fitted.
> [Individual holds and required tests](../README.md)

**[Gru · rear shell only · P1S](kevin-psu-rear-cap-square-M3-P1S.3mf) · FIT PRINT ONLY.**
Two M3 DIN 562 square nuts replace the heat-sets. Reuse the 4 mm keyed face.
The front cap and earlier rear shell are printed. The face fitted that shell.
**2026-12-30 · [Revised 71 mm shell](#short-rear-housing) print cancelled to prioritize the X motor block.** Fit with the
existing face, inlet, harness and electrical installation remain unverified.

Gru's 75 mm shell was scrapped after the
unsupported ledge failed. The owner cancelled the next revision with a raised bezel.
The revised [71 mm shell](kevin-psu-rear-cap.stl) and existing [4 mm full face](kevin-psu-iec-panel.stl)
form a matched pair. The previous diagonal fasteners will not line up.

## M5 arm fit print

**[Stuart · both M5 arms in Bambu Studio](kevin-psu-arms-M5-A1-mini.3mf)** · A1 mini,
black Generic PETG, 0.4 mm nozzle, 0.20 mm layers, four walls, 30% gyroid and no supports.
2 h 24 min estimated, 51.77 g. Open the project with its saved orientation.
[Plate and bore checks](../../tools/checks/results/2026-12-29-arms-stuart.txt).

The project contains the existing Ø5.5 mm revision. If the frame pads on the old pair
already measure 5.5 mm, printing the same shape again will not increase head support.
If the old pads have the 6.4 mm holes, this is the replacement pair for a bench fit.

**Earlier pair unidentified.** The owner reports M6-sized holes on the printed arms.
The current STLs have Ø5.5 mm holes through the 6 mm frame pads. The earlier
50 mm files have Ø6.4 mm holes there. Both versions have Ø7 mm access holes
on the supply side and an Ø11.2 mm lower head recess on each arm.
The `-M5.stl` suffix distinguishes the current pair in Bambu Studio. Renaming
the files did not change their geometry. [Arm checks and identification](../../tools/checks/#psu-arm-identification-december-29)
The original smooth-pilot arms lack the cap joints.
The [print history](../README.md#psu-print-history) distinguishes all three versions.

The owner reports that an M5 head nearly passes through the printed part. Measure the
**inner pad at the frame** and the screw head. With an Ø8.5 mm head centered on
an Ø5.5 mm hole the radial bearing land is 1.5 mm. The Ø7 mm outer hole admits the
hex key. An M6 shank passing through the inner pad would rule out a nominal Ø5.5 mm bore.

[Installed pair with the supply and caps hidden](exposed.png) · [Front seats](front-seat.png) · [Rear seats](rear-seat.png)

A centered Ø10 × Ø5.3 × 1 mm washer fits the current CAD seats. It adds 1 mm
to the grip. Confirm the actual bore size, washer seating and T-nut engagement
before choosing hardware. No arm geometry changed in this review.
[Measurements](../../tools/checks/results/2026-12-29-x-drive.txt) · [Open arm check #27](https://git.farh.net/farhoodlabs/printer-kevin/issues/27)

## Cap fastening hold

Both cap bodies use two front- or rear-facing **M3×16 socket heads**, each into a thin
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
The slots and counterbores use two 0.20 mm bridge steps. The [geometry check](../../tools/checks/results/2026-12-28-full-face-fit.txt)
tests the approach from the open end, slide, stop, anti-rotation, retention, shank, head and
withdrawal path. Verify real tool access, clamping, bridge sag, tolerance and repeated removal.
The upper seat sample represents only a flange joint.

![Caps, brackets, clearance and removal](preview.png)

## Files under review

All sizes are in mm in print orientation. The third dimension is the print height. The STLs already sit
on Z = 0. The PETG assumptions, first layers and short bridges need validation.

| Held design | Bed face | Size |
|---|---|---|
| **HOLD** [Front bracket](kevin-psu-bracket-front-M5.stl) | Rear end with diagonal | 50 × 63.75 × 36 |
| **HOLD** [Rear bracket](kevin-psu-bracket-rear-M5.stl) | Front end with diagonal | 50 × 63.75 × 25 |
| **HOLD** [Upper seat sample](kevin-psu-nut-sample.stl) | Cut end down, slot opening up | 7 × 11.6 × 10 |
| **HOLD** [Standard front cap](kevin-psu-front-cap.stl) | Flat front face, cavity up | 57.2 × 66.5 × 60.02 |
| **HOLD** [Short rear cap](kevin-psu-rear-cap.stl) | Flat IEC mounting face down, tabs up | 57.2 × 68.2 × 71 |
| **HOLD** [IEC panel](kevin-psu-iec-panel.stl) | Bevelled outside face down | 57.2 × 68.2 × 6 including lips |

Both standard caps have the Farhood Labs F recessed 0.8 mm. The front keeps 2.4 mm
of backing and lies flat on the bed. The rear side keeps 3 mm of backing. The caps and
inlet panel use Inland Yellow PETG (SolidCraft estimate `#FFB51B`). Use black for the brackets. The bracket source and printer assembly show
grey with highlighted faces for inspection. The PSU review shows the black finish.
STL files carry geometry only, so select the filament in the slicer.

The [OV5640 camera](../x-camera/) mounts on the X beam independently of the PSU.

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
| Rear cap and IEC support | Shell at Y −177 to −106. The face spans Y −181 to −177 and both lips reach Y −175. Lower edge at Z −1. |

The cap and idler start and finish at the same height. Their front faces line up with an 18 mm gap.
The PSU case itself sits 2.1 mm above the datum. Its inner face is **50 mm from the extrusion**,
including any thermal interfaces. The 50 mm revision moves the PSU and both caps outward 3 mm.
The earlier 47 mm arms are superseded. The hollow nose overlaps the supply by 23 mm. This
puts the supply 11.3 mm forward and 2.7 mm lower than the superseded solid-cap design.

Both brackets have a 4 × 4 diagonal between the lower and middle ribs on the end that prints first.
A 1.75 mm bevel trims the upper frame seat. The lower seat has an Ø11.2 mm
counterbore. The grip under each M5 head stays at 6 mm despite the wider frame pad.
The `FrameBore` parameter controls all four Ø5.5 mm M5 clearance holes. The earlier 50 mm
pair has Ø6.4 mm holes at the same centres. The tool holes remain Ø7 mm.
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
  The installed 12-link count reaches both limits in the model. Verify loose cable exits
  separately from the drive belt and accelerometer lead.

## Proposed assembly sequence to validate

1. With the PSU and caps off, load the two M5 screws through each arm's open end.
   Pass the hex key through the Ø7 access holes in the supply plate. Fit the screws to
   the T-nuts in the extrusion. The frame seats are 6 mm thick and the M5 pairs are 184 mm apart.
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
   Install the [two thin M3 square nuts](#short-rear-housing) in the rear shell before seating the face.
   The two M3×8 buttons release the face and inlet together. Support the face during withdrawal.
   Install the M3×16 cap screws before fitting the face. Remove the face before reaching those screws.
   The cap and PSU stay attached. Do not pull on leads or work on an energized supply.

### Short rear housing

[Gru · fit project](kevin-psu-rear-cap-square-M3-P1S.3mf) ·
[SolidCraft source](kevin-uhp350-rear.sc) · [Checks](../../tools/checks/results/2026-12-29-iec-square.txt)

**Only the yellow shell changed.** The existing keyed face, both cap screws and
41 mm button pitch stay the same. The two heat-set bores are gone. Use two
**M3 DIN 562 square nuts, 5.5 × 5.5 × 1.8 mm**, and two **M3×8 button heads**.

| On Kevin | Closed joint |
|---|---|
| [![Whole printer](rear-on-kevin.png)](../../cad/kevin-printer.sc) | ![Keyed face with both buttons](rear-installed.png) |
| ![Shell with face and nuts removed](rear-load.png) | ![Shell with nuts seated behind holes](rear-nuts.png) |

1. With the inlet face off and the long key groove on top, insert one nut flat through
   each square opening. Keep its threaded hole facing you. Both openings are on the
   rear mating face. The large round holes farther right are for the M3×16 cap screws.
2. Push each nut fully in, then slide it down about 5.8 mm to the stop. The slot
   is 6 mm wide and 2.4 mm deep. The holes line up behind the Ø3.4 mm passages.
   The 2.85 mm stop allows 0.10 mm of downward travel past centre.
3. Fit the keyed plate and start both M3×8 screws before tightening either.
   The plate closes the loading windows. With the plate removed the nuts can slide
   back out through those windows if the shell is inverted. The pockets have a
   continuous 1 mm wall toward the inlet and a blind back toward the wires.
   Check printed fit, screw pickup, retention, roof sag and removal with power disconnected.

The plate and shell retain the 57.2 × 68.2 mm outline and 3 mm bevels ending
1 mm before the joint. A 0.4 mm break on each edge forms the relieved seam.
The loading windows reduce the contact area to 1,822.30 mm² at Y −177.
The [assembly comparison](../../tools/checks/results/2026-12-29-iec-square-cad.txt)
checks both printed surfaces and the P1S project. The model includes the nuts and
buttons. The actual snap-in inlet, wiring and connectors are absent.

#### Locating lips and bridge support

![Section through the upper lip and its two supporting walls](iec-lip-section.png)

Two lips on the back locate the face before the buttons clamp it. The 34 mm lip goes at the top
and the 22 mm lip at the bottom. Both are 2 mm wide and project 2 mm. The 0.4 mm entry bevel
and 0.3 mm corner chamfers ease insertion. The shell has closed grooves 34.3 and 22.3 mm long,
2.3 mm wide and 2.6 mm deep. Nominal clearance is 0.15 mm per side and 0.6 mm under the roof.
Verify that both lips enter without forcing, the face seats without rocking, and the inlet
and wiring can withdraw with the cover. The face has a 4 mm body and prints 6 mm high.

![Shell in the saved P1S orientation](rear-bed.png)

The flat IEC seat goes on textured PEI, opening down, tabs up. Use Inland Yellow
PETG with the Generic PETG profile, 0.4 mm nozzle, 0.20 mm layers, **two walls**,
35% gyroid, no supports. Bambu Studio estimates 2 h 18 min and 60.18 g on Gru.
A five-wall slice turned inside the opening before reaching a wall on layer 26.
The [path check](../../tools/checks/psu_bridges.py) rejects that slice. The reviewed
project crosses the 6 mm slots at L26, turns 90° for the 3.6 mm shoulders at L27
and closes the blind tips at L34. Check any reslice before use.

![Section through one M3×8 button and its square nut in the assembled joint](iec-square-section.png)

The recessed heads sit 0.15 mm below the outer surface. Under each M3×8 head the
plate contributes 2.2 mm and the shell 2.6 mm. Each screw reaches 1.4 mm past the
1.8 mm nut and stops 0.8 mm short of the blind end. Check the existing plate
for cracks around the counterbores, especially the 0.95 mm strip by the clip relief.

The [parent design](https://www.printables.com/model/189270-ratrig-v-minion-untethered-mod)
names the [Adam Tech IEC-GS-1-100](https://www.rxelectronics.pt/datasheet/e6/iec-gs-1-100.pdf).
The face uses a 27.9 × 47.2 mm R2 opening and a 1 mm lip. It seats the reference 3 mm
flange at Y−181.0. The 48 mm extension and 4 mm face place the flat inlet face **55 mm from the PSU**,
20 mm closer than the original arrangement. The 30.5 mm reference depth leaves 24.5 mm past
the bare tabs. The owner's 53 mm wired allowance leaves 2 mm nominal. The owner sets the
wire length. The [depth check](../../tools/checks/results/2026-12-29-iec-square.txt) cannot
establish physical snap fit, insulation clearance or connected lead bends.

At the end facing the middle of the PSU a full-height 5 mm return and 45° internal ramp
close the former 12.6 mm channel. The nominal side gap is 0.8 mm over the PSU envelope.
The shell still overlaps the last 23 mm of the supply.

### One-piece removable cap

The [front SolidCraft design](kevin-uhp350-cap.sc) includes the recessed mark. The continuous wall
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
and the bridge over the recessed mark. [Bambu Studio checks](../../tools/checks/results/2026-12-28-removable-cap.txt)
cover an earlier revision. The [front slice](../../tools/checks/results/2026-12-28-flat-seat-bambu.txt) remains current for that part only.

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
[front](kevin-uhp350-cap.sc) and [rear](kevin-uhp350-rear.sc) caps. [build.py](build.py) handles the print rotations.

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

### Recessed marks

The [Farhood Labs F](https://git.farh.net/farhoodlabs/logos/src/branch/main/alternates/f-side/farhood-labs-f-mark-mono.svg)
is part of both SolidCraft designs. The 30.4 mm marks use a single filament. The inner
prompt stays flush. Check first-layer contact and bridging over the front mark.
The normal build exports both marks directly. The optional `--solidcraft` flag also
writes `placed-*.stl` at the STEP datum for comparisons.

## Evidence and limits

See the [square nut and supply checks](../../tools/checks/results/2026-12-28-psu-hardware.txt),
[current cap checks](../../tools/checks/results/2026-12-29-iec-square.txt),
[IEC assembly check](../../tools/checks/results/2026-12-29-iec-square-cad.txt) and
[decision record](../../docs/decisions.md#power-supply-mount). Frame and bed checks use envelopes.
The actual accelerometer position, wiring bends, fastener lengths on the machine, material creep,
and vibration remain unverified.

## Credits

The front cap uses the facets of Rat Rig's `PP000044-y_idler_V01_20230628.stl`.
It and the unchanged [idler reference](ratrig-y_idler.stl) carry
[CC BY-NC-SA 4.0](LICENSE-CC-BY-NC-SA-4.0), © Rat Rig. The brackets, new one-piece rear shell and scripts are original work under [GPL-3.0](../../LICENSE).
Aldoale's CC BY-ND files stay outside this repository. The recessed F is the Farhood Labs mark linked above.
