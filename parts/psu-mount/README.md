# UHP-350 power supply mount

> [!CAUTION]
> **PRINT HOLD — ALL PARTS. DO NOT PRINT.** Treat every design and variant as suspect.
> Extensive printability and hands-on assembly validation are outstanding. This overrides all
> earlier print advice, CAD checks, slicer results and reports of a part being fitted.
> [Individual holds and required tests](../README.md)

**HOLD.** The proposed assembly combines two brackets, one removable front cap and
a plain rear side panel. The supply sits alongside the Y extrusion. Keep Aldoale's original back cover
and IEC support from [Printables 298752](https://www.printables.com/model/298752-uhp-350-power-supply-for-ratring-v-minion-slim-sup).
Those parts are external inputs.

**[Print history](../README.md#psu-print-history), 2026-12-28.** Both reinforced arms
are printed. The personal one-piece cap with the recessed F mark is printing. The front
arm still has Ø2.8 mm pilots. A change for thread-forming screws would be a front arm
revision and reprint. No change or reprint has been requested.

![The cap beside the idler, the cap pulled forward, the braced ends, print orientations and the optional camera arm](preview.png)

## Files under review

All sizes are in mm in print orientation. The third dimension is the print height. The STLs already sit
on Z = 0. The PETG assumptions, first layers and short bridges need validation.

| Held design | Bed face | Size |
|---|---|---|
| **HOLD** [Front bracket](kevin-psu-bracket-front.stl) | Rear end with diagonal | 47 × 63.75 × 36 |
| **HOLD** [Rear bracket](kevin-psu-bracket-rear.stl) | Front end with diagonal | 47 × 63.75 × 25 |
| **HOLD** [Upper seat sample](kevin-psu-nut-sample.stl) | Cut end down, slot opening up | 7 × 11.6 × 10 |
| **HOLD** [Standard front cap](kevin-psu-front-cap.stl) | Flat front face, cavity up | 57.2 × 66.5 × 60.02 |
| **HOLD** [Rear side panel](kevin-psu-rear-panel.stl) | Flat inside down, counterbores up | 61.6 × 68.2 × 2.7 |
| **HOLD** [Alternate cap for the camera](kevin-psu-front-cap-camera.stl) | Front down, two screw bosses up | 57.2 × 66.5 × 60.02 |
| **HOLD** [Optional camera arm](kevin-psu-cap-camera-arm.stl) | Straight lower edge, pivot level | 22 × 103.95 × 16.98 |

The standard cap has two recessed fixing holes and no camera holes. Its public STL is plain. The
[personal build](#personal-build) **also remains on HOLD** and cuts the Farhood Labs F-side mark **0.8 mm into** the front, leaving 2.4 mm
of the 3.2 mm wall underneath. The whole cap takes one filament. The mark faces the build plate and
nothing projects below it. The proposed colour for the cap and rear panel is yellow PETG. The SolidCraft colour is
`#f2c40d`. The brackets and optional camera arm are black. STL files carry geometry only, so select
the filament in the slicer.

**For the camera**, substitute `kevin-psu-front-cap-camera.stl` for the standard cap. Its internal bosses
support the two M3×16 screws that attach the arm. The foot would cover part of the mark, so that
variant always has a plain face. The [idler arm](../camera-arm/) remains an independent option with the
standard PSU cap.

## Fit and alignment

The frame follows [the case drawing](../../docs/frame-geometry.md). The bottom of the Y idler is Z = 0,
positive Y points forward and the extrusion's PSU side is X = −30. The STEP idler's front is at
Y = 128.024. The bracket faces and supply positions use the following nominal dimensions.

| Feature | Position or size |
|---|---|
| UHP-350 envelope | X −108 to −77, Y −129 to 91, Z 2.1 to 64.1 |
| Cap next to the Y idler | X −124.4 to −67.2, Y 68 to 128.024, Z 0 to 66.5 |
| M6 pairs on the two slot lines | Y 69.5 and −114.5, Z 15 and 45 |
| Supply M3 centres | Y 88 and −126, Z 9.9 and 56.3 |
| Supply fasteners | Four M3×8 socket heads through Ø3.4 bores into thin M3 DIN 562 square nuts |
| Cover pilots at both ends | X −74.5, Z 18.1 and 48.1, Ø2.8 × 10 deep |
| Front cap side | Integral 3.8 mm wall, 5 mm return, 45° internal ramp, 7 mm exterior bevel |
| Original rear cover and IEC support | Cover ends at Y −199.6, IEC support at −204.5, lower edge Z −1 |

The cap and idler start and finish at the same height. Their front faces line up with a 15 mm gap.
The PSU case itself sits 2.1 mm above the datum. Its inner face is 47 mm from the extrusion, 15 mm
farther out than the estimated original position. The hollow nose overlaps the supply by 23 mm. This
puts the supply 11.3 mm forward and 2.7 mm lower than the superseded solid-cap design.

Both brackets have a 4 × 4 diagonal between the lower and middle ribs on the end that prints first.
The middle rib has 3 mm root fillets. The 15 mm lane from X −67.2 to −52.2 stays open above Z 33
for the bed accelerometer and its wire. The idler's 5 mm top bevel, lower bevel rising 10 over 13,
and tapered cheeks carry across to the cap. The screw-side relief is 3 mm deep to preserve the
upper fixing, the outer one 5 mm.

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
  curve, orientation, cooling and load before relying on any margin.
- **Belt clearance (#26).** The [model](../../docs/frame-geometry.md#y-belt-beside-the-psu)
  gives 1.775 and 1.842 mm above the front and rear upper M6 heads. The older check
  envelope intersects both. Verify actual clearance over travel before release.
- **Y drag chain ([#65](https://git.farh.net/farhoodlabs/printer-kevin/issues/65)).**
  The [bed bracket](../y-chain/) comes closest at 39.21 mm from each reinforced arm.
  The estimated rear travel exceeds the ten-link reference's reach. Verify the installed
  count and loose cable exits separately from the drive belt and accelerometer lead.

## Proposed assembly sequence to validate

1. Fit each bracket to the extrusion with two M6 screws and T-nuts. The extrusion plate is 6 mm thick.
   Use the Ø7 access holes in the supply plate before installing the PSU. The M6 pairs are 184 mm apart.
2. With both covers off, slide two thin M3 square nuts into the front bracket from the front and two
   into the rear bracket from the rear. Hold each in position until its screw engages.
3. Start all four M3×8 socket heads from the supply side through the 2 mm flange into the brackets.
   The model uses Ø5.5 × 3 heads without washers and a slim 2.5 mm key. The tip extends 2.2 mm
   past the clamped nut. Verify head seating, driver access and clearance to the actual terminals.
   Check the wire route through the lower 10 mm slot and both covers with the supply fastened.
   Fit the front cap from the front with two M3×18 socket heads. The seats leave 9.2 mm of plastic,
   giving 8.8 mm of engagement in the bracket pilots. The former M3×35 through-bolts do not fit this design.
4. To reach the terminals, isolate power first and remove the optional camera arm if fitted.
   Remove both front M3×18 screws, keeping the M3×8 supply fasteners engaged.
   Support the entire nose and move it 25 mm forward along +Y. There is no rail or catch.
   See the SolidCraft exploded view `PSU | Terminal access +25 mm`.
5. Refit the external back cover and IEC support, with the plain rear panel on the four existing mounts.
   The stock cover STL has a 0.4 mm web across each rear screw bore between the counterbore and the
   Ø3.3 passage. Check that both passages are open on the printed cover. The rear panel has Ø3.2
   through holes with Ø6 × 1.5 counterbores.
6. If using the camera cap, attach the arm with two M3×16 screws through its front tunnels.
   The bosses give 12 mm of thread in plastic. The three-finger hinge takes an M5×20 and nut and the
   [C920 adapter](../c920-webcam-adapter/). The pivot is 58 mm ahead of the cap, about 14 mm above
   the bed surface and 69 mm off the bed centre. A C920 clears the modelled print through 30° of tilt
   toward the bed. At 45° it enters the print envelope.

### One-piece removable cap

Both variants use [the same SolidCraft source](kevin-uhp350-cap.sc). The continuous wall
and 45° inner ramp replace the 1.27 mm corner of the old door. The section measures
9.39 mm normal to the unchanged 7 × 7 mm bevel, between the top and bottom edge bands.
The four M3×10 side screws and separate front panel are retired. Only the
rear access panel is separate. See [#60](https://git.farh.net/farhoodlabs/printer-kevin/issues/60).

At +25 mm each of the four Ø8 mm terminal tool gauges has 3.75 mm of clearance.
The closed cap blocks outward slip of the loose square nuts. The front M3×8 screws
retain them during removal. The flange relief leaves 0.34 mm minimum clearance to
the nominal supply envelope, and the centred nuts have 0.25 mm. The checks include
80 mm of withdrawal with four straight Ø4.5 mm lead gauges. Confirm actual bends,
strain relief, terminal insulation, cooling, flange fit and repeated screw use on the machine.

Print orientation is face down, cavity up. Check the counterbore shoulders, pilot holes
and the bridge over the private mark. [Bambu Studio checks](../../tools/checks/results/2026-12-28-removable-cap.txt)
cover both printers. The personal cap's print is in progress. Physical fit remains open.

## Regenerate

Use `solidcraft-cli` and Python with numpy, trimesh, shapely and manifold3d from the repository
root. The preview also uses Pillow 10.1 or later. Edit the pockets in
[the bracket design](kevin-uhp350-reinforced.sc). The saved view `UHP | Thin square nut` shows
the upper front slot. [brackets.py](brackets.py) exports both bodies and enables the suppressed
`UHP sample - front upper seat` feature in a temporary session for the sample. It also exports the
[cap design](kevin-uhp350-cap.sc) twice, enabling its two suppressed boss and pilot
pairs for the camera version. [endcap.py](endcap.py) supplies the rear panel and optional
local mark. [build.py](build.py) handles the camera arm and print rotations.

```sh
python parts/psu-mount/build.py out/psu-mount-build parts/psu-mount/ratrig-y_idler.stl
python tools/checks/psu_mount.py out/psu-mount-build
python parts/psu-mount/preview.py out/psu-mount-build out/preview.png
python tools/verify.py out
```

All `kevin-psu-*.stl` files are on hold. The `assembled-*.stl` files, `ref-*.stl` and `ref.pkl` are
for modelling and checks. Use a separate output directory, then copy the public print STLs and preview
here when updating the design. The [rear fit check](../../tools/checks/) also needs the original back
cover, with optional original door and IEC support.

### Personal build

Use the one-colour SVG from `alternates/f-side/farhood-labs-f-mark-mono.svg` in the Farhood Labs
logos repository. Keep the source and this output outside the public tree. The script uses the closed
M/L/Z polygons and the even-odd fill of that specific SVG. The imprint is 30.4 mm square. The terminal
prompt remains flush. Check that the prompt sticks to the plate and that the solid layer over the
recess bridges cleanly. The optional `--solidcraft` switch writes `placed-*.stl` at the full STEP
assembly coordinates. Insert these at identity in the aligned copy, with no centring or rotation.

```sh
python parts/psu-mount/build.py ../kevin-personal parts/psu-mount/ratrig-y_idler.stl --logo-svg ../farhood-labs-f-mark-mono.svg --solidcraft
python tools/checks/psu_mount.py ../kevin-personal
```

## Evidence and limits

See the [square nut and supply checks](../../tools/checks/results/2026-12-27-psu-nuts.txt),
[current cap checks](../../tools/checks/results/2026-12-28-removable-cap.txt),
[rear cover checks](../../tools/checks/results/2026-12-27-psu-back-cover.txt) and
[decision record](../../docs/decisions.md#power-supply-mount). Frame and bed checks use envelopes.
The actual accelerometer position, wiring bends, fastener lengths on the machine, material creep,
vibration and camera steadiness remain unverified.

## Credits

Both front caps use the facets of Rat Rig's `PP000044-y_idler_V01_20230628.stl`.
They and the unchanged [idler reference](ratrig-y_idler.stl) carry
[CC BY-NC-SA 4.0](LICENSE-CC-BY-NC-SA-4.0), © Rat Rig. The brackets, plain rear panel drawn to the
existing screw pattern, arm and scripts are original work under [GPL-3.0](../../LICENSE).
Aldoale's CC BY-ND files and the personal logo source stay outside this repository.
