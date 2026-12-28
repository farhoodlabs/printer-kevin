# EVA 3 FBS backplate for a 9 mm X belt

> [!CAUTION]
> **PRINT HOLD — ALL PARTS. DO NOT PRINT.** Treat every design and variant as suspect.
> Extensive printability and hands-on assembly validation are outstanding. This overrides all
> earlier print advice, CAD checks, slicer results and reports of a part being fitted.
> [Individual holds and required tests](../README.md)

This set was designed for Squirrelbrain's front-fixed FBS 1.1 toolhead and Kevin's existing
`x-belt-grabber-9mm`. Keep `duct 1.0`, the twin 5015 housing, brace, chain mount and spacer.
**HOLD.** The backplate triggered a cantilever warning and neither cover has a proven installation sequence.

![Duct face, belt face and covers](preview.png)

## Files under review

| File | Bed face | Size in mm |
|---|---|---|
| **HOLD** [Backplate](kevin-fbs-9mm-backplate.stl) | Flat carriage face | 44 × 66.5 × 17 |
| **HOLD** [Left cable cover](kevin-fbs-9mm-panel-left.stl) | Outside of cover | 26.29 × 47.10 × 7.4 |
| **HOLD** [Right cable cover](kevin-fbs-9mm-panel-right.stl) | Outside of cover | 26.29 × 47.10 × 7.4 |

The STLs are already oriented. The left cover is on the lower-X side in the machine.
The covers sliced cleanly without supports. For the plate, OrcaSlicer warned about a
cantilever with supports off. The grabber pocket has a 13.6 mm bridge and just 0.25 mm
clearance on each broad face. With a 0.4 mm nozzle and 0.20 mm layers, **normal automatic
supports, snug, 25° threshold, build plate only off, 0.20 mm top gap** cleared the warning.
The supported trial is not a release. The no-support target remains unresolved. Check the grabber pocket, insert bores and actual slide travel.

## Fit

The previous 9 mm backplate widened to 57.2 mm at the blowers and intersected both FBS
covers. The original 44 mm FBS plate took a narrower belt. The new plate keeps the FBS
ports, through holes and chain interface and rebuilds the section 20.4–49.85 mm above the
bottom. The covers retain their screw tabs and clips with 0.30 mm relief at the new band.

- Reuse the four M3×35 mounting screws. The upper pair seat 0.5 mm farther back than
  in the supplied assembly. Mount the covers before the blower housing and chain mount.
  Their clips engage the housing and the chain hardware crosses the left cover's removal path.
- Route the return through the flared lower opening. Fold the fixed end into the 2 mm pitch
  rack. The other end goes in the sliding 9 mm grabber with its square M3 nut. The M3×40
  tension screw enters from the low-X side. Check the actual belt width against the grabber's
  9.1 mm groove. Check free motion, pulley alignment and belt tracking before applying tension.
- The machine model shows a smooth belt backing. The checks exclude mating threads and do
  not simulate tooth engagement, belt flex, loads or full carriage travel. Recheck input shaping
  after changing the X drive.

## Regenerate

From the repository root with numpy, trimesh, manifold3d and shapely installed, plus Pillow
for the preview, run

```sh
python parts/eva-fbs-9mm/build.py out/eva-fbs-9mm-build
python tools/checks/eva_fbs_9mm.py out/eva-fbs-9mm-build
python parts/eva-fbs-9mm/preview.py out/eva-fbs-9mm-build parts/eva-fbs-9mm/preview.png
```

`assembled-*.stl` keeps machine coordinates for CAD. The `kevin-fbs-9mm-*.stl` files are held for review.
The [optional assembly check](../../tools/checks/README.md#external-inputs) also rebuilds the
belt display mesh. [Measured results](../../tools/checks/results/2026-12-27-eva-fbs-9mm.txt).

## Sources

Squirrelbrain's [EVA 3 FBS/Narrow front-fixed mod](https://www.printables.com/model/301153-eva-3_fbsnarrow-front-fixed-mod)
and [RatRig V-Minion with SB mods](https://www.printables.com/model/310673-ratrig_v-minion-with-sb-mods),
based on EVA 3. The three unmodified reference shapes in `reference/` are triangulated from the
mounted FBS 1.1 assembly. `plate.stl` is `back_cartesian_fi (1)` and the two covers are
`CABLE_PANELS` and `CABLE_PANELS (2)`. These inputs and the modified printable meshes carry
[CC BY-NC-SA 4.0](LICENSE-CC-BY-NC-SA-4.0). The complete machine, blower and external
9 mm hardware stay outside this folder.
