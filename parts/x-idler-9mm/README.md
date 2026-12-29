# X idler housing for the 9 mm belt

> [!CAUTION]
> **PRINT HOLD — ALL PARTS. DO NOT PRINT.** [Fit review #77](https://git.farh.net/farhoodlabs/printer-kevin/issues/77)

**HOLD** [`14mm_idler_9mm_v1.3mf`](14mm_idler_9mm_v1.3mf)

The 14 mm dimension is the space **between the housing walls along the axle**.
Kevin's bearing measures 12.8 mm across. Use one 0.5 mm shim on each inner race for
the fit check. That gives 13.8 mm and leaves 0.2 mm total before tightening.
Combining 1 mm and 0.5 mm would overfill this pocket by 0.3 mm.

## Installed trial

[Whole printer](x-whole.png) · [Axle seat](x-idler.png) · [Opposite face](x-idler-front.png) · [Belt entry](x-throat.png)

The original [Dan Cernogorsky housing](https://www.printables.com/model/297798-ratrig-v-minion-9mm-x-belt-mod)
is unchanged, under [CC BY-NC-SA 4.0](LICENSE-CC-BY-NC-SA-4.0). The 3MF is the print source.
The trial hardware in [Kevin](../../cad/kevin-printer.sc) uses assumed Ø17 mm flanges,
a Ø12 mm roller with 10.4 mm between flanges and Ø6.5 × Ø5.1 mm shims. The flange
envelope clears the pocket by 0.50 mm during insertion at Ø17 mm. Ø18 mm interferes.
Check the actual flange diameter, width across the flanges, shim diameters and inner-race contact.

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
used the saved orientation with the broad flat end down and beam socket up.
Inspect the axle bore roofs and bridged layers before release.
