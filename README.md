# Kevin has moved to [Gitea](https://git.farh.net/farhoodlabs/printer-kevin)

**[Open the current Kevin project](https://git.farh.net/farhoodlabs/printer-kevin)** for the latest designs, print holds and assembly notes.

[Get the editable model](https://git.farh.net/farhoodlabs/printer-kevin#user-content-get-the-files) · [Build status](https://git.farh.net/farhoodlabs/printer-kevin#user-content-build-status) · [Printable parts](https://git.farh.net/farhoodlabs/printer-kevin#user-content-parts-in-this-repository) · [Report an issue](https://git.farh.net/farhoodlabs/printer-kevin/issues)

This GitHub copy preserves the project history. The snapshot below may be out of date.

---

# Kevin

![Kevin in SolidCraft, showing the EVA toolhead, X and Z cable chains, side spool and yellow power supply caps](cad/kevin.png)

[SolidCraft assembly](cad/) · [Build and assembly chart](parts/README.md#build-status) · [Open issues](https://github.com/farhoodlabs/printer-kevin/issues)

> [!CAUTION]
> **Print hold except for the [seven first-fit plates](parts/README.md).** Treat every design and variant as suspect.
> Extensive printability and hands-on assembly validation are outstanding. This overrides all
> earlier print advice, CAD checks, slicer results and reports of a part being fitted.
> [Individual holds and required tests](parts/README.md)

kevin is a RatRig V-Minion, black and yellow, carrying most of Squirrelbrain's V-Minion mods and a growing set of
its own parts. This repository holds what is known about the build and unvalidated designs for it.

Kevin's EVA toolhead parts use **ABS**. The other yellow parts use [Inland Yellow PETG](https://www.microcenter.com/product/503781/inland-175mm-yellow-petg-3d-printer-filament-1kg-spool-%2822-lbs%29).
The [SolidCraft preview](cad/) uses `#FFB51B` as an estimate of this warmer yellow.

- **What is fitted**, with part numbers and the numbers it runs at: this page.
- **How it got there**, incidents and measurements: [`docs/notes.md`](docs/notes.md), the running log.
- **The frame, measured**: [`docs/frame-geometry.md`](docs/frame-geometry.md), for anyone drawing parts that bolt
  to a V-Minion with these mods.
- **Parts drawn for kevin**: [`parts/`](parts/), with the hold register, design files and validation notes.

The live Klipper and Moonraker configuration is in
[farhoodliquor/printer-configs](https://git.farh.net/farhoodliquor/printer-configs) (`printer-kevin.cfg`,
`toolhead-kevin.cfg`, `moonraker/moonraker-kevin.cfg` and the shared macro files). A copy of RatRig's published
V-Minion files is in [farhoodliquor/printers](https://git.farh.net/farhoodliquor/printers) under
`parts/kevin/v-minion/`.

[Build and assembly chart](parts/README.md#build-status) updated 2026-12-30. The owner has printed [both cases](parts/README.md#case-print-history)
and [both 50 mm PSU arms](parts/README.md#psu-print-history). The owner reports oversized
holes on the physical arms. The current Ø5.5 mm frame bores are verified in the files only.
Hardware fit remains open. Gru's 75 mm rear cap failed at the unsupported panel seat.
The next print was cancelled because the inlet bezel projected from the rear face.
The [current shell and full-width face](parts/psu-mount/#short-rear-housing) meet on a relieved seam with two locating lips.
The front cap and keyed IEC face are printed. The face fits the previous insert shell.
The owner cancelled the square-nut shell print to prioritize the X motor block. The shell still needs a fit check.
The original X block and idler printed on Gru. The [revised motor block](parts/x-motor-cage-9mm/) has a full upper wall, four M5 screws and no chain mount. Print and fit are pending.
Review every finished part [on the full printer](cad/kevin-printer.sc)
against its actual print mesh before recommending a print.

## The machine

| | |
|---|---|
| Base | RatRig V-Minion: cartesian, bed moves in Y, X on a cantilevered gantry, 180 × 180 × 180 mm |
| Frame | 3060 extrusion: 270 mm under the bed, a 115 mm cross piece, a 345 mm column |
| Travel in the config | X −4 to 180, Y −6 to 185, Z −1 to 180 mm |
| Z drive | Squirrelbrain's belted Z ("Z Drive V2"), 80:16 reduction, 8 mm of travel per motor turn |
| Cable chains | Squirrelbrain's Z and X drag chains and [three-hole Y chain](parts/y-chain/) on 6d6178's fixed frame mount. The existing foot fits. Kevin has 12 moving links. |
| Toolhead | EVA 3 with Squirrelbrain's front-fixed hotend mod (FBS/Narrow), Orbiter 2 extruder, two 5015 part-cooling blowers |
| Hotend | Trianglelab CHC V6 with an ATC Semitec 104NT thermistor, 0.4 mm nozzle. A Phaetus Dragon HF is planned |
| Probe | BLTouch, also the Z endstop |
| Bed | Fabreeko HoneyBadger, 180 W at 24 V, on three silicone mounts with M4 screws |
| Accelerometers | Two BTT ADXL345 V2.0 boards on USB, always connected: toolhead for X and Z, bed carriage for Y |
| Spool holder | DJ_Designs' front-mounted holder |
| Lighting | A 14-LED Neopixel strip inside a 3030 slot, in andre2000's holders under Biny's clear diffuser |
| Extras | Orbiter filament sensor with an unload button, a USB webcam |
| Colours and material | Black and yellow. ABS for the EVA toolhead, PETG for the case and frame parts |

### Motion

| Axis | Motor | Driver current | Drive |
|---|---|---|---|
| X | OMC 17HM19-2004S, 0.9°, 2.0 A, 46 N·cm | 1.7 A | 20-tooth GT2 pulley, 40 mm per turn |
| Y | OMC 17HM19-2004S | 1.7 A | 20-tooth GT2 pulley, 40 mm per turn |
| Z | OMC 17HM15-0904S, 0.9°, 0.9 A (per the config's notes) | 0.8 A | belted, 80:16 |
| Extruder | Orbiter 2 | 0.85 A | rotation distance 4.637 |

- TMC2209 drivers over UART, 64 microsteps with interpolation on X, Y and Z, 16 on the extruder.
- **Limits:** X and Y 500 mm/s and 10,000 mm/s²; Z 80 mm/s and 3,000 mm/s². Set from step-loss ladders on
  2026-12-24: Y ran clean at 600 mm/s and 10,000 mm/s² and lost steps at 12,500.
- **Homing:** X and Y are sensorless at 40 mm/s, with the current dropped to 0.6 A for the home. Stall thresholds
  110 (X) and 145 (Y). Z homes on the BLTouch.
- **Input shaper**, measured 2026-12-25 at 1.7 A: X `mzv` 86.8 Hz, Y `3hump_ei` 108.8 Hz, Z `mzv` 52.4 Hz. Y has a
  strong resonance near 63 Hz and a second near 120 Hz; the shaper's smoothing limit on Y is about 7,900 mm/s².
- **1.7 A needs moving air on the drivers.** Without a fan the Y driver hit its 150°C shutdown while holding still.
  With a fan clip from `parts/skr2-driver-fan-clip/` fitted, neither X nor Y raised the 120°C warning flag through
  a resonance sweep and a ten-minute hold (2026-12-25). A long print in the closed case has not been checked yet.

### Bed and probe

- Mesh: 5 × 5 between (35, 5) and (175, 160). BLTouch offset from the nozzle: X +29, Y −14 mm.
- Three bed mounts, adjusted with `SCREWS_TILT_CALCULATE` (probe points 22,102 / 97,65 / 97,140). On these
  silicone mounts clockwise lowers the bed.
- Bed limited to 100°C in the config; the hottest filament preset uses 80°C.

## Electronics

| | |
|---|---|
| Mainboard | BigTreeTech SKR 2 (STM32F429), since 2026-12-24. An SKR Mini E3 V3.0 before that |
| Host | Raspberry Pi 4 on a microSD card |
| Link | The Pi's UART to the SKR 2's TFT header (USART1) at 500,000 baud, three twisted wires |
| Bootloader | Katapult on the same UART and baud, so the board is updated from the host with no power cycle |
| Screen | Waveshare 4.3" DSI, 800 × 480, capacitive touch, running KlipperScreen |
| Supply | Mean Well UHP-350-24 on 120 VAC. The bed alone draws 7.5 A at 24 V. |
| Planned DC feeds | Both cases receive 24 V. A buck converter inside the [front case](parts/front-case/) supplies 5 V to the Pi. The [rear case](parts/rear-case/) takes 24 V for the SKR 2. The converter mount and [cable routes](https://github.com/farhoodlabs/printer-kevin/issues/25) are pending. |
| Power control | Manual. No power relay or Moonraker power device. |

### What plugs in where on the SKR 2

| Device | Connector | Pin |
|---|---|---|
| X motor | socket 1 | step `PE2`, dir `PE1`, enable `PE3`, UART `PE0` |
| Y motor | socket 2 | `PD5`, `PD4`, `PD6`, `PD3` |
| (empty) | socket 3 | |
| Z motor | socket 4 (E0) | `PD15`, `PD14`, `PC7`, `PC6` |
| Extruder motor | socket 5 (E1) | `PD11`, `PD10`, `PD13`, `PD12` |
| X and Y stall signals | DIAG jumpers under sockets 1 and 2 only | `PC1`, `PC3` |
| Driver power | on the board | `PC13`, must be on |
| Hotend heater, thermistor | HE0, TH0 | `PB3`, `PA2` |
| Bed heater, thermistor | BED, TB | `PD7`, `PA1` |
| Part cooling fans | FAN2 | `PB5` |
| Hotend fan | FAN1 | `PB6` |
| Case fan, and the 25 mm driver fan with it | FAN0 | `PB7`, runs while the motors are on |
| BLTouch | SERVOS (control) and Probe (trigger) | `PE5`, `PE4` |
| LED strip | RGB | `PE6` |
| Host | TFT header: the Pi's pin 8 to `PA10`, pin 10 to `PA9`, pin 6 to ground | |

The filament sensor's two signals go to the Pi, not the board: filament sense on GPIO6 and the unload button on
GPIO5, powered from the Pi's 3.3 V.

Why the UART: the SKR 2's USB-A socket and its cables were unreliable. Klipper's batch mode put the link at about
68% busy at 250,000 baud in the worst case this printer can ask for (0.5 mm segments at 500 mm/s and
10,000 mm/s²), so it runs at 500,000.

### Screen

The Waveshare panel needs these lines in the Pi's `config.txt` for touch to work; the kernel's own driver for
its touch controller does not:

```
display_auto_detect=0
dtoverlay=vc4-kms-dsi-waveshare-800x480,disable_touch
dtoverlay=rpi-ft5406
```

## Software

- Klipper, mainline, v0.14.0 on both the host and the board. Kalico would be the only fork considered.
- Moonraker v0.11, Mainsail, KlipperScreen v0.4.8, crowsnest for the camera, Obico.
- Moonraker v0.11 checks the `Host` header: a host name that is not `.local` has to be listed under
  `cors_domains` or the web interface cannot connect.
- OrcaSlicer profiles, scaled to the limits above. Layer heights are whole multiples of 0.02 mm, one Z full step.

| Profile | Outer / inner wall | Print acceleration | Travel |
|---|---|---|---|
| Standard, Strong | 165 / 335 mm/s | 4,200 mm/s² | 335 mm/s at 6,000 |
| Faster | 335 / 415 | 5,600 | 415 at 8,000 |
| Fastest | 500 / 500 | 7,000 | 500 at 10,000 |
| TPU | 60 / 65 | 1,400 to 2,100 | 250 at 4,000 |

With the current hotend the filament's flow limit, not these numbers, sets the speed on most walls.

## The mods, and whose they are

All listed parts are on **HOLD** for printing. Links document provenance only.

| Part | By | Where | Licence |
|---|---|---|---|
| V-Minion | Rat Rig | [github.com/Rat-Rig/V-Minion](https://github.com/Rat-Rig/V-Minion) | CC BY-NC-SA 4.0 |
| Belted Z (Z Drive V2), Z and X drag chains | Squirrelbrain | [Printables 310673](https://www.printables.com/model/310673-ratrig_v-minion-with-sb-mods) (whole machine), [134083](https://www.printables.com/model/134083-ratrig-v-minion-belted-z-assembly-mod) (first belted Z) | see the pages |
| Y-axis drag chain, 3-hole version | Squirrelbrain | [Printables 155232](https://www.printables.com/model/155232) | CC BY-SA |
| Fixed frame mount for that Y chain. His frame mount runs into the 3030 corner bracket; this one clears it | 6d6178 | [Printables 445573](https://www.printables.com/model/445573-fixed-y-chain-frame-mount-for-squirrelbrain-v-mini) | CC BY-SA |
| Electronics enclosure and its Pi mounts | Squirrelbrain | [Printables 303376](https://www.printables.com/model/303376-ratrig-v-minion-electronics-enclosure) | CC BY-NC-SA 4.0 |
| EVA 3 FBS/Narrow, front fixed: the hotend is held from the front of the toolhead, not through its sides | Squirrelbrain | [Printables 301153](https://www.printables.com/model/301153-eva-3_fbsnarrow-front-fixed-mod) | CC BY-NC-SA |
| Spool holder, front mounted: two M6 screws into 3030 T-nuts, spools up to 76 mm wide, leaves the side of the extrusion free for the belted Z | DJ_Designs | [Printables 548546](https://www.printables.com/model/548546-v-minion-spool-holder-front-mounted) | CC BY-NC-SA |
| Slim support for a Mean Well UHP-350 power supply, with a snap-in IEC inlet. The current design replaces the IEC support and both covers. See `parts/psu-mount/`. A remix of ivan5rov's Untethered Mod ([189270](https://www.printables.com/model/189270)) | Aldoale | [Printables 298752](https://www.printables.com/model/298752-uhp-350-power-supply-for-ratring-v-minion-slim-sup) | CC BY-ND |
| Filament guide for the top of the belted Z: an arm on the Z cap with an M10 push-fit for the filament tube | Marcin Miszewski | [Printables 404258](https://www.printables.com/model/404258-ratrig-v-minion-filament-guide-belted-z-v2) | CC BY-NC |
| Neopixel holder that sits inside a 3030 slot | andre2000 | [Printables 343959](https://www.printables.com/model/343959-3030-extrusion-neopixel-inline-holder) | CC BY-SA |
| PanzerObserver OV5640 camera interface reference. Kevin uses a [new back, keyed cover and bracket](parts/x-camera/). | Biny, after Slidr | [Printables 763681](https://www.printables.com/model/763681-webcam-mount-for-v-minion) | Public domain |
| Light diffuser for a 3030 slot, printed in clear filament | Biny | [Printables 294993](https://www.printables.com/model/294993-3030-slot-light-difuser) | CC BY |

Licences are as each page showed them on 2026-12-25 (the filament guide: 2026-12-26). The ones placed in the
machine's model are inside [`cad/kevin-printer.sc`](cad/), with Mean Well's model of the supply; the rest are on
their pages.

The case fitted now is Squirrelbrain's lid, with a cable cutout added in the corner by the Z riser, on a taller
version of his bottom, with the Pi and the SKR 2 sharing it.

## Why things are the way they are

[`docs/decisions.md`](docs/decisions.md) is the decision record: what was decided, who asked, why, what was
rejected, what each claim rests on, and what is still unverified. [`docs/notes.md`](docs/notes.md) is the
running log it draws on.

## Parts in this repository

**Seven first-fit plates are listed below.** The [part register](parts/README.md) supersedes all prior recommendations.
The owner reported that both M3 screws and nuts failed to fit the [front Pi mounts](https://github.com/farhoodlabs/printer-kevin/issues/53).
The revised M3 base is printed. Hardware fit is unconfirmed. [Rear base nut insertion](https://github.com/farhoodlabs/printer-kevin/issues/31) is a separate issue.

| Folder | What | State |
|---|---|---|
| [`parts/eva-fbs-9mm/`](parts/eva-fbs-9mm/) | ABS toolhead parts. FBS 1.1 backplate with a 1 mm landing and matching right cover, original left cover | **HOLD — DO NOT PRINT** |
| [`parts/front-case/`](parts/front-case/) | Front case with four M3 posts for the owner's reamed Pi, 5 V exhaust fan and recessed screen leaning back 25° | **HOLD — DO NOT PRINT** |
| [`parts/rear-case/`](parts/rear-case/) | SKR 2 moved forward 12 mm, four upright 2510s in the raised black rear panel and a recessed 4010 exhaust mount in the lid | **HOLD — DO NOT PRINT** |
| [`parts/screen-mount/`](parts/screen-mount/) | The back plate of the Waveshare screen, which closes the front case's open front | **FIT PRINT ONLY** · [A1 mini plate](parts/screen-mount/kevin-screen-plate-A1-mini.3mf) |
| [`parts/skr2-driver-fan-clip/`](parts/skr2-driver-fan-clip/) | A friction-fit clip holding a 25 mm fan over the X and Y driver heatsinks, and a ducted version | **HOLD — DO NOT PRINT** |
| [Fixed OV5640 on the X beam](parts/x-camera/) | Two housing halves on one plate. The XZ carrier has its own plate. | **FIT PRINT ONLY** · Stuart · [Cover and back](parts/x-camera/kevin-ov5640-housing-A1-mini.3mf) · [Carrier](parts/x-camera/kevin-x-camera-mount-A1-mini.3mf) |
| [X motor cage](parts/x-motor-cage-9mm/) | Four M5×10 screws, no rail stop or chain mount. Motor over Z. Allow for a longer 9 mm belt. 1.65 mm clearance [#76](https://github.com/farhoodlabs/printer-kevin/issues/76) | **FIT PRINT ONLY** · [Gru](parts/x-motor-cage-9mm/kevin-x-motor-cage-9mm-4xM5-clean-P1S.3mf) |
| [X idler](parts/x-idler-9mm/) | 18.8 mm throat, 14 mm axial pocket. Ø17.8 mm flanges clear by 0.496 mm in CAD. [#77](https://github.com/farhoodlabs/printer-kevin/issues/77) | **FIT PRINT ONLY · A1 mini 3MF** |
| [SolidCraft machine](cad/) | December 30 assembly with the fixed camera, 9 mm X idler trial, linked cases, both fan sets, Y chain, 50 mm PSU mounts, recessed F caps and removable IEC panel. | **HOLD — DO NOT PRINT** |
| [`parts/psu-mount/`](parts/psu-mount/) | UHP-350 brackets with 50 mm clear to the Y extrusion. Front aligned with the Y idler. Rear shortened 20 mm with a removable full-width IEC face. | **FIT PRINT ONLY** · [Rear shell on Gru](parts/psu-mount/kevin-psu-rear-cap-square-M3-P1S.3mf) and [arms on Stuart](parts/psu-mount/kevin-psu-arms-M5-A1-mini.3mf). All other files held. |
| [`parts/y-chain/`](parts/y-chain/) | SolidCraft assembly reference with the corrected frame foot, bed bracket, hardware and 12 moving links. [Travel and service checks](tools/checks/results/2026-12-29-cad-y-chain.txt) | **HOLD — DO NOT PRINT** |
| [`tools/`](tools/) | `stepbox.py` for frame measurements, `render.py` for previews, `verify.py` for part rebuilds and CAD reference checks, and [`checks/`](tools/checks/) for clearance results | |

Both [front case halves](parts/front-case/), the [rear case and three samples](parts/rear-case/#held-files)
and [UHP-350 brackets, sample and both removable caps](parts/psu-mount/) export from SolidCraft.
Both [4010 grilles](parts/rear-case/#lid-exhaust) have 19 open cells and four recessed M3 hex nuts.
The four M3×16 socket heads per fan face the inside of the case.
The Pi, SKR 2 and supply use thin M3 DIN 562 square nuts in the local trial. The Pi takes M3×10 screws.
The SKR 2 and supply take M3×8. The lid screws use three more thin M3 square nuts in the
[front base](parts/front-case/#pi-m3-mounts) and four in the [rear base](parts/rear-case/#lid-nut-seats-in-the-rear-bottom).
The [front case installation and lid lift](parts/front-case/#how-it-sits-on-the-frame) fail the
frame check. Each [cap joint](parts/psu-mount/#cap-fastening-hold) uses two M3×16 screws into thin square nuts. Test retention and repeated removal.
The [SolidCraft assembly](cad/) uses the current part files. Keep `cad/` and `parts/` together.
The four M5 frame screws have 6 mm of grip at the arms.

A full rebuild requires `solidcraft-cli`. Run `KEVIN_ASSEMBLY=cad/kevin-printer.sc python3 tools/verify.py out`
for all 24 outputs and the installed [Y-chain check](tools/checks/#y-chain).
The [assembly audit](cad/#the-file) compares 18 installed parts with 18 STLs and checks all seven Bambu plates against their meshes.
The [installed X drive check](tools/checks/results/2026-12-30-x-clean.txt) checks the motor block and trial idler against the beam, rail and belt.
Check the hold labels without a rebuild with `python3 tools/print_hold.py`. The [PSU instructions](parts/psu-mount/#regenerate) cover print orientation, assembly coordinates, preview generation and the optional recessed marks.

### Not here

- **Third-party lid and screen marks.** Both PSU caps include the recessed Farhood Labs F in the standard files.
- **The screen's first mount and its front frame.** The mount on the machine now was reworked from John Harvey's
  mount for the BTT TFT43 (Printables 1867696, CC BY-NC 4.0); `parts/screen-mount/` is drawn to replace it. The
  front frame drawn for it is still used and is not in this repository.
- **Parts whose licence is not known:** the original camera arm, and the DIN-rail holders.
- **Anything about the network or accounts.** Host names, addresses and tokens stay on the host.

## Licence

- The [Y-chain SolidCraft reference](parts/y-chain/) combines Squirrelbrain's three-hole carrier
  and 6d6178's corrected foot under CC BY-SA. See the [credit and changes](parts/y-chain/#sources).
- This repository's own work (notes, scripts, the fan clip, the X beam camera mount, the power supply mount, the screen mount): GPL-3.0, see `LICENSE`.
- The removable front cap in `parts/psu-mount/` adapts Rat Rig's Y idler
  and carries its CC BY-NC-SA 4.0 licence. The brackets and short rear shell are this repository's own work.
- The [FBS reference and adapted meshes](parts/eva-fbs-9mm/#sources) carry Squirrelbrain's CC BY-NC-SA 4.0 licence.
- The original Rat Rig Y idler in `parts/psu-mount/` is also CC BY-NC-SA 4.0.
- `cad/kevin-printer.sc` holds other people's parts beside this repository's own. Each keeps its author's licence;
  [`cad/README.md`](cad/README.md) names every one.
- `parts/x-motor-cage-9mm/` is a remix of Dan Cernogorsky's 9 mm X motor cage and carries its licence, CC BY-NC-SA 4.0.
- [The original 14 mm idler housing](parts/x-idler-9mm/) is from Dan Cernogorsky's [9 mm X belt mod](https://www.printables.com/model/297798-ratrig-v-minion-9mm-x-belt-mod), CC BY-NC-SA 4.0.
- `parts/front-case/` and `parts/rear-case/` are remixes of Squirrelbrain's enclosure and carry its licence,
  **CC BY-NC-SA 4.0**: share and adapt with credit, not for sale, under the same licence. Each has its own
  `LICENSE`.
