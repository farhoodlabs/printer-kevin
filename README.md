# kevin

kevin is a RatRig V-Minion, black and yellow, carrying most of Squirrelbrain's V-Minion mods and a growing set of
its own parts. This repository holds what is known about the build and the printable parts drawn for it.

- **What is fitted**, with part numbers and the numbers it runs at: this page.
- **How it got there**, incidents and measurements: [`docs/notes.md`](docs/notes.md), the running log.
- **The frame, measured**: [`docs/frame-geometry.md`](docs/frame-geometry.md), for anyone drawing parts that bolt
  to a V-Minion with these mods.
- **Parts drawn for kevin**: [`parts/`](parts/), each with its source script, print files and a README.

The live Klipper and Moonraker configuration is in
[farhoodliquor/printer-configs](https://git.farh.net/farhoodliquor/printer-configs) (`printer-kevin.cfg`,
`toolhead-kevin.cfg`, `moonraker/moonraker-kevin.cfg` and the shared macro files). A copy of RatRig's published
V-Minion files is in [farhoodliquor/printers](https://git.farh.net/farhoodliquor/printers) under
`parts/kevin/v-minion/`.

State on 2026-12-25. "Planned" and "unprinted" mean exactly that.

## The machine

| | |
|---|---|
| Base | RatRig V-Minion: cartesian, bed moves in Y, X on a cantilevered gantry, 180 × 180 × 180 mm |
| Frame | 3060 extrusion: 270 mm under the bed, a 115 mm cross piece, a 345 mm column |
| Travel in the config | X −4 to 180, Y −6 to 185, Z −1 to 180 mm |
| Z drive | Squirrelbrain's belted Z ("Z Drive V2"), 80:16 reduction, 8 mm of travel per motor turn |
| Cable chains | Squirrelbrain's Z and X drag chains, and his Y-axis drag chain (3-hole version) on 6d6178's fixed frame mount |
| Toolhead | EVA 3 with Squirrelbrain's front-fixed hotend mod (FBS/Narrow), Orbiter 2 extruder, two 5015 part-cooling blowers |
| Hotend | Trianglelab CHC V6 with an ATC Semitec 104NT thermistor, 0.4 mm nozzle. A Phaetus Dragon HF is planned |
| Probe | BLTouch, also the Z endstop |
| Bed | Fabreeko HoneyBadger, 180 W at 24 V, on three silicone mounts with M4 screws |
| Accelerometers | Two BTT ADXL345 V2.0 boards on USB, always connected: toolhead for X and Z, bed carriage for Y |
| Spool holder | DJ_Designs' front-mounted holder |
| Lighting | A 14-LED Neopixel strip inside a 3030 slot, in andre2000's holders under Biny's clear diffuser |
| Extras | Orbiter filament sensor with an unload button, a USB webcam |
| Colours and material | Black and yellow. kevin's own parts are PETG |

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
| Supply | 24 V, a Mean Well UHP-350 going by the support it sits in (Aldoale's slim support). The bed alone draws 7.5 A |
| Power relay | None at present. A 10 A relay module on the 24 V side is planned, in the front case |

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

| Part | By | Where | Licence |
|---|---|---|---|
| V-Minion | Rat Rig | [github.com/Rat-Rig/V-Minion](https://github.com/Rat-Rig/V-Minion) | CC BY-NC-SA 4.0 |
| Belted Z (Z Drive V2), Z and X drag chains | Squirrelbrain | [Printables 310673](https://www.printables.com/model/310673-ratrig_v-minion-with-sb-mods) (whole machine), [134083](https://www.printables.com/model/134083-ratrig-v-minion-belted-z-assembly-mod) (first belted Z) | see the pages |
| Y-axis drag chain, 3-hole version | Squirrelbrain | [Printables 155232](https://www.printables.com/model/155232) | see the page |
| Fixed frame mount for that Y chain. His frame mount runs into the 3030 corner bracket; this one clears it | 6d6178 | [Printables 445573](https://www.printables.com/model/445573-fixed-y-chain-frame-mount-for-squirrelbrain-v-mini) | CC BY-SA |
| Electronics enclosure and its Pi mounts | Squirrelbrain | [Printables 303376](https://www.printables.com/model/303376-ratrig-v-minion-electronics-enclosure) | CC BY-NC-SA 4.0 |
| EVA 3 FBS/Narrow, front fixed: the hotend is held from the front of the toolhead, not through its sides | Squirrelbrain | [Printables 301153](https://www.printables.com/model/301153-eva-3_fbsnarrow-front-fixed-mod) | CC BY-NC-SA |
| Spool holder, front mounted: two M6 screws into 3030 T-nuts, spools up to 76 mm wide, leaves the side of the extrusion free for the belted Z | DJ_Designs | [Printables 548546](https://www.printables.com/model/548546-v-minion-spool-holder-front-mounted) | CC BY-NC-SA |
| Slim support for a Mean Well UHP-350 power supply, with a snap-in IEC inlet. kevin keeps its four covers; its two supports are replaced by `parts/psu-mount/`. A remix of ivan5rov's Untethered Mod ([189270](https://www.printables.com/model/189270)) | Aldoale | [Printables 298752](https://www.printables.com/model/298752-uhp-350-power-supply-for-ratring-v-minion-slim-sup) | CC BY-ND |
| Filament guide for the top of the belted Z: an arm on the Z cap with an M10 push-fit for the filament tube | Marcin Miszewski | [Printables 404258](https://www.printables.com/model/404258-ratrig-v-minion-filament-guide-belted-z-v2) | CC BY-NC |
| Neopixel holder that sits inside a 3030 slot | andre2000 | [Printables 343959](https://www.printables.com/model/343959-3030-extrusion-neopixel-inline-holder) | CC BY-SA |
| PanzerObserver housing for an OV5640 strip camera (tray and cover; his mount for the X motor cage is replaced by `parts/riser-camera-mount/`). **Not fitted yet** | Biny, after Slidr | [Printables 763681](https://www.printables.com/model/763681-webcam-mount-for-v-minion) | Public domain |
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

| Folder | What | State |
|---|---|---|
| [`parts/front-case/`](parts/front-case/) | A second case in Squirrelbrain's style for the corner in front of the cross piece: the Pi on four fixed posts, the relay, a 5 V exhaust fan, and the screen set into its front, leaning back 25° | Drawn, checked in the model, **unprinted** |
| [`parts/rear-case/`](parts/rear-case/) | His rear case redrawn for the SKR 2 alone: driver row under the vent slots, three 25 mm fans behind the slots aimed at the drivers, a 40 mm fan in the lid | Bottom **printed** 2026-12-26 in an earlier form; its nut slots were redrawn after that. As it is now: checked in the model, **unprinted** |
| [`parts/screen-mount/`](parts/screen-mount/) | The back plate of the Waveshare screen, which closes the front case's open front | Drawn, checked in the model, **unprinted** |
| [`parts/skr2-driver-fan-clip/`](parts/skr2-driver-fan-clip/) | A friction-fit clip holding a 25 mm fan over the X and Y driver heatsinks, and a ducted version | **Fitted**; the 1.7 A test passed with one of the two on the drivers |
| [`parts/c920-webcam-adapter/`](parts/c920-webcam-adapter/) | A GoPro-style two-finger hinge to a 1/4"-20 bolt, for a Logitech C920 or C930e. Nothing on kevin holds a GoPro-style arm since the arm on the supply's cap was removed | Drawn, **unprinted** |
| [`parts/psu-mount/`](parts/psu-mount/) | Two end brackets that hold the UHP-350 15 mm further out and 15 mm higher than Aldoale's supports and take his front cover, back cover, IEC support and side door unchanged | Drawn, checked in the model, **unprinted** |
| [`parts/riser-camera-mount/`](parts/riser-camera-mount/) | A strip on the Z riser's front face that holds an OV5640 strip camera upright in its PanzerObserver housing at the riser's corner nearer the bed, behind a spool on the spool holder, turning about its long axis to face the bed | Drawn, checked in the model, **unprinted** |
| [`parts/x-motor-cage-9mm/`](parts/x-motor-cage-9mm/) | Dan Cernogorsky's X motor cage for a 9 mm belt, with the two holes and nut slots that Squirrelbrain's drag chain base bolts to | Drawn, checked in the model, **unprinted** |
| [`cad/`](cad/) | `kevin-printer.sc`: the whole machine as one SolidCraft design, with every part above in its place, the third-party parts kevin carries and Mean Well's model of the supply; and the recipe that exports the print files from it | 90.6 MB; the design as it stood on 2026-12-26 |
| [`tools/`](tools/) | `stepbox.py`, a small STEP reader used to measure the frame; `render.py`, the renderer for the previews; `verify.py`, which rebuilds every part and compares it with the committed file; [`checks/`](tools/checks/), the clash checks and their results | |

Every part is generated by a Python script (numpy, shapely, trimesh, manifold3d) that sits beside its print
files, with the dimensions and where each came from at the top.

### Not here

- **Anything about the network or accounts.** Host names, addresses and tokens stay on the host.
- **Not added so far:** kevin's lid and screen frame with the logos on them (left out for now, the owner,
  2026-12-25); the screen's first mount, reworked from John Harvey's mount for the BTT TFT43 (Printables 1867696),
  which `parts/screen-mount/` is drawn to replace, and the front frame drawn for it, which is still used; the arm
  the camera used to hang from; and the DIN-rail holders.

## Licence

- This repository's own work (notes, scripts, the fan clip, the webcam adapter, the power supply mount, the screen mount): GPL-3.0, see `LICENSE`.
- `parts/psu-mount/ratrig-y_idler.stl` is Rat Rig's Y idler, which the brackets are placed against: CC BY-NC-SA 4.0.
  The brackets are this repository's own work.
- `cad/kevin-printer.sc` holds other people's parts beside this repository's own. Each keeps its author's licence;
  [`cad/README.md`](cad/README.md) names every one.
- `parts/x-motor-cage-9mm/` is a remix of Dan Cernogorsky's 9 mm X motor cage and carries its licence, CC BY-NC-SA 4.0.
- `parts/front-case/` and `parts/rear-case/` are remixes of Squirrelbrain's enclosure and carry its licence,
  **CC BY-NC-SA 4.0**: share and adapt with credit, not for sale, under the same licence. Each has its own
  `LICENSE`.
