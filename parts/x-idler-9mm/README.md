# X idler housing for the 9 mm belt

**2026-12-29 · Printed on Gru (P1S).** The original X block and idler printed successfully. The December 30 motor block change leaves the idler unchanged. Hardware fit and belt tracking are still open. The exact P1S plate was not recorded.

**FIT PRINT ONLY** · [Open the finished housing in Bambu Studio](kevin-x-idler-9mm-18p8-A1-mini.3mf)

Stuart · A1 mini, 0.4 mm nozzle, textured PEI, black Generic PETG, 0.20 mm Standard,
four walls and 30% gyroid. Flat end down, beam socket up. No supports or brim.
Slice Plate gives 55m29s, 17.92 g and 125 layers. [Physical fit pending in #77](https://git.farh.net/farhoodlabs/printer-kevin/issues/77).

> **PRINT HOLD — ALL OTHER FILES.** This review applies only to the linked Bambu project.

- **HOLD** `kevin-x-idler-9mm-18p8.stl` · verification export of [the linked design](kevin-x-idler-9mm-18p8.sc)
- **HOLD** [`14mm_idler_9mm_v1.3mf`](14mm_idler_9mm_v1.3mf) · original reference

The 14 mm dimension is the space **between the housing walls along the axle**.
Kevin's bearing measures 12.8 mm across. Use one 0.5 mm shim on each inner race for
the fit check. That gives 13.8 mm and leaves 0.2 mm total before tightening.
Combining 1 mm and 0.5 mm would overfill this pocket by 0.3 mm.

## Installed trial

[Whole printer](x-whole.png) · [Axle seat](x-idler.png) · [Opposite face](x-idler-front.png) · [Belt entry](x-throat.png)

Kevin's housing adapts [Dan Cernogorsky’s original](https://www.printables.com/model/297798-ratrig-v-minion-9mm-x-belt-mod).
Both are licensed under [CC BY-NC-SA 4.0](LICENSE-CC-BY-NC-SA-4.0). The source 3MF is unchanged.
The owner measured **Ø17.8 mm across the flanges**. The original housing left 0.097 mm
radially. The SolidCraft revision opens only the throat and seat to 18.8 mm and R9.4.
The installed part clears the roller by at least 0.496 mm through insertion, or
0.346 mm allowing for 0.15 mm radial play in the Ø5.3 mm bores. The axle centre,
mounting faces and 14 mm axial pocket stay fixed.

The [trial hardware](../../cad/kevin-printer.sc) uses the measured OD.
The Ø12 mm roller, 10.4 mm between flanges, 12.8 mm overall envelope and
Ø6.5 × Ø5.1 mm shim diameters remain assumptions. Check inner-race contact.

The two Ø5.3 mm bores take a trial M5×30 socket head with a **separate 1 mm
flat washer under the head**. The original M5×25 only reaches 1.1 mm into the
5 mm slot nut. A bare M5×30 has 0.05 mm nominal clearance to the extrusion core.
The washer increases that to 1.05 mm while retaining full nominal nut coverage.
Verify thread engagement and tip clearance with the actual nut and screw.

Fit the belt around the roller before closing the axle stack. Feed the roller
and shims from the beam side of the pocket, align the bores, then pass the axle
through both walls into the slot nut. Check that the roller turns freely after
clamping and that the belt tracks clear of both flanges across X travel. The belt
centre is 0.10 mm off the nominal roller centre in CAD. The motor end still needs
the actual 9 mm pulley on the [corrected motor block](../x-motor-cage-9mm/).

The [Bambu Studio review](../../tools/checks/results/2026-12-29-x-drive.txt)
found a maximum 3.4 mm bridge span. Check for sag at the bore roofs and pocket
before assembly. Rebuild the comparison STL with `python3 build.py <output-directory>`.
Changes to the source, mesh or plate require a fresh installed and sliced review.
