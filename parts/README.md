# Print register

**2026-12-30 · [OV5640 cover and back on Stuart](x-camera/kevin-ov5640-housing-A1-mini.3mf)** · Black PETG, 50 min 38 s, 13.81 g. [Installed views and bench fit](x-camera/#housing-fit). This plate leaves out the carrier.

**2026-12-30 · [X motor block without chain mounts for Gru](x-motor-cage-9mm/kevin-x-motor-cage-9mm-4xM5-clean-P1S.3mf)** · Look for four M5 seats and no small holes flanking the center opening. [Installed views and changes](x-motor-cage-9mm/). The rear PSU shell job was cancelled. [Build and assembly chart](#build-status)

**2026-12-29 · Printed on Gru (P1S).** The earlier X motor block with its rail stop and the idler both printed successfully. Hardware fit and belt tracking are still open. The exact P1S plate was not recorded.

[**First fit on Stuart · 9 mm X idler**](x-idler-9mm/kevin-x-idler-9mm-18p8-A1-mini.3mf) · [Assembly, hardware and checks](x-idler-9mm/).

**2026-12-30 · [Camera and XZ chain carrier alone on Stuart](x-camera/kevin-x-camera-mount-A1-mini.3mf)** · Black PETG, motor face down, 1 h 36 min, 30.34 g. [Installed views and fit order](x-camera/). The earlier riser bracket and shells are retired.

[**M5 PSU arms on Stuart**](psu-mount/kevin-psu-arms-M5-A1-mini.3mf) · Black PETG, both arms on one plate. [Bore and slice checks](psu-mount/#m5-arm-fit-print).

[**Screen back plate on Stuart**](screen-mount/kevin-screen-plate-A1-mini.3mf) · [Installed views and checks](screen-mount/). Use the existing bezel.

[**Rear PSU shell on Gru**](psu-mount/kevin-psu-rear-cap-square-M3-P1S.3mf) · Two thin M3 square nuts. Reuse the keyed face. [Load and fit](psu-mount/#short-rear-housing).

Only these seven Bambu projects are cleared for first fit.

> [!CAUTION]
> **All other files on hold.** Treat every design as suspect. Every part requires extensive
> printability and hands-on assembly validation. This includes parts previously fitted, private variants,
> all CAD bodies, hidden alternatives, historical revisions, references, and any new or unlisted output.
> Earlier advice to print the rear lid is withdrawn. The owner reported unusable nut pockets and
> about ten hours of wasted printing. The exact physical failure has not been isolated.

Reproducing a mesh, a zero-overlap CAD check and a slicer producing toolpaths cannot establish
that a person can install the hardware. The same applies to one successful print of a related part.
The notes below identify what to investigate first. **Every row also needs the full review below.**

Before recommending **any** print, show the owner the finished part on the full
[Kevin assembly](../cad/kevin-printer.sc), verify its actual print surfaces against that
installed body and review the Bambu Studio toolpaths with supports off. This includes
fit prints. Repeat after every change. [Review procedure](../AGENTS.md)

## Build status

Updated 2026-12-30. A completed print records the part on hand. Hardware fit is tracked separately.

- **First, dry-fit the revised X block and the existing idler.** Check that the idler turns freely with one 0.5 mm shim per side and that the motor clears the column in its shifted position.
- **Rear PSU shell print cancelled.** Once the shell is available, bench-fit the existing IEC face with two thin square nuts and both M3×8 screws. Check that the face seats flush and comes off again.
- **Frame mounting is blocked.** The owner reports oversized holes on both PSU arms. The [front base and lid](#case-print-history) each hit hardware along the tested paths.

| Part | Print | Next check |
|---|---|---|
| [X motor block](x-motor-cage-9mm/) | Original printed. Earlier replacements superseded. Clean block print and fit unconfirmed. | Use `4xM5-clean` with the full upper wall. Move 35.3 mm toward Z. Attach the chain only to the XZ carrier. Verify the longer belt and 9 mm pulley. |
| [X idler](x-idler-9mm/) | Printed on Gru | Check equal 0.5 mm shims, axle reach, free spin and tracking. |
| [FBS 9 mm backplate](eva-fbs-9mm/) | ABS job started Dec 29, outcome unconfirmed | [#78](https://github.com/farhoodlabs/printer-kevin/issues/78) closed for the slicer defect. Check [bridge sag](eva-fbs-9mm/landing.png) and slider travel on the print. |
| FBS left and right panels | Plate contents unconfirmed | ABS for all EVA parts. Use the revised right cover. Check clips and assembly sequence around the chain and blowers. |
| 9 mm belt grabber | Existing design | Verify belt fit in the 9.1 mm groove. |
| [Fixed camera bracket](x-camera/) | First fit on Stuart, print unconfirmed | Check two M5 nuts on 12 mm centers, two thin square M3 chain nuts and the tie path. Leave the camera inserts out during this check. |
| [OV5640 cover and keyed back](x-camera/#housing-fit) | Started on Stuart, Dec 30. Result pending. | Earlier housing fit with the cable plugged in. Verify this seat, wire turn and two square nuts before mounting. |
| [Front bottom](front-case/) | Printed | [#67](https://github.com/farhoodlabs/printer-kevin/issues/67) · Y idler blocks the tested installation path. Check Pi M3 seats on the bench. |
| Front lid | Printed | [#28](https://github.com/farhoodlabs/printer-kevin/issues/28) · Straight lift hits a corner bolt after 2 mm in CAD. Check fan and screen fit separately. |
| [Screen bezel and back plate](screen-mount/) | Bezel printed, plate unprinted | Check screw access, cable bend and lid removal. |
| [Rear bottom](rear-case/) | Printed | Fit the SKR 2 and four 2510s. Check nut pickup. |
| Rear lid | Original printed and kept | Bevel revision unprinted. Check fan and lift with the base populated. |
| [Front and rear PSU arms](psu-mount/) | Both printed, oversized holes reported | M5 head seating unresolved. The Ø5.5 mm bores are verified in the current files only. |
| Front PSU cap | Printed | Check the two M3 joints and removal. |
| [Rear PSU shell](psu-mount/#short-rear-housing) | **Cancelled** · 71 mm square-nut revision | [#56](https://github.com/farhoodlabs/printer-kevin/issues/56) · Check both DIN 562 nuts slide into place, screw pickup and lead space. |
| IEC face | Printed, fits the earlier shell | Reuse with two M3×8 buttons. Check both keyed lips on the revised shell. |
| [Y chain and mounts](y-chain/) | Existing foot fits and works, 12 links confirmed | Check cable slack under load at both ends. Lid access tradeoff accepted. |
| 24 V feeds to both cases | Routing pending | [#25](https://github.com/farhoodlabs/printer-kevin/issues/25) · Check both routes and service slack. Manual power, no relay. |
| Front 24 V to 5 V buck converter mount | Deferred | Select converter and location inside the Pi case. |
| SKR fan clip and duct | Previously printed | Earlier cooling options. The new base carries four fans. |
| Rear split-post sample | Printed, nut fits | Confirm access in the printed base. |
| 2510 pocket, SKR post and PSU nut samples | No print reported | Check the full parts already on hand first. |

## Cases and display

### Case print history

**Assembly hold.** The printed front lid hits the corner plate bolts on lift (#28), and the
front base hits the idler along the tested installation path (#67).
[Frame check](../tools/checks/results/2026-12-28-case-on-frame.txt)

**2026-12-28.** The owner has printed both lids and both bottoms. The rear lid on hand
predates the bevel correction and is being kept. No reprint is planned for that correction.
Only the rear split-post sample has confirmed nut fit. Full assembly checks remain open.

| Part and revision | Print status | STL SHA-256 |
|---|---|---|
| [Front bottom #62](https://github.com/farhoodlabs/printer-kevin/issues/62), 13 mm Pi feet | Printed | `4fdc82310e6d9709c2bedac348723b093704736afa34e09c9ba2dffb62fefcad` |
| [Rear bottom #61](https://github.com/farhoodlabs/printer-kevin/issues/61), four square lid seats | Printed | `88a51312d78e10e7cef3c866581eb47c7f20cc93f81a1035230c5b9599fb07d8` |
| Rear lid, original bevel with visible marks | Printed | `9da13cc661c6961dddc007fc32bfe84751b2e8d71c043ba746cdf4e49297abf8` |
| [Rear lid #64](https://github.com/farhoodlabs/printer-kevin/issues/64), corrected bevel | Unprinted | `0f9c8f6713945b7e0a97e82d8243d659d83d8d1f2492c51880bd00ad45224c04` |
| [Front lid #63](https://github.com/farhoodlabs/printer-kevin/issues/63), recessed 4010 nuts | Printed | `736bb149227ccf3d48eb03777dc4f57c5e45abf8d59d86d5911821402448c766` |

The hashes identify the files supplied for each reported print and the current revisions.
The actual slicer inputs were not independently verified. A new STL has its own print history.

### Case and display checks

| Status | File | Printability concern | Assembly check still needed |
|---|---|---|---|
| **HOLD** | `rear-case/kevin-rear-case-bottom.sc` | Check the raised rear grille, four pockets and three suppressed samples. | Confirm the shifted board, leads and all four fan frames fit. |
| **HOLD** | `rear-case/kevin-rear-case-top.sc` | Check the upper bevel, grille relief and four recessed 4010 seats. | Check lift and baffle fit with the carrier populated. |
| **HOLD** | `rear-case/kevin-2510-pocket-sample.stl` | Inspect seven cells, the hex corners, floor, dividers and screw roofs. | Lower a 2510 onto the shelf, load two hex nuts from behind and check M3×16 pickup from the board side. |
| **HOLD** | `rear-case/kevin-skr2-post-sample.stl` | Check the flush entry, bridge sag, square seat and washer on this 28 × 16 mm floor section. | [Test sequence](rear-case/#skr-2-post-sample) for a thin DIN 562 M3 nut and M3×8 screw. Record fit before extending the design. |
| **HOLD** | `rear-case/kevin-rear-lid-nut-sample.stl` | Check the two bridges over the split post's side slot. | Test a 5.5 × 5.5 × 1.8 mm DIN 562 nut, M3 pickup and removal. |
| **HOLD** | `rear-case/kevin-rear-case-bottom.stl` | [#61](https://github.com/farhoodlabs/printer-kevin/issues/61) covers four stepped square-nut seats for the lid. [#31](https://github.com/farhoodlabs/printer-kevin/issues/31) covers the separate SKR 2 posts. | Verify bridges and real nut fit. Check all three samples, screw starts, board, wiring and removal. |
| **HOLD** | `rear-case/kevin-rear-case-top.stl` | [#64](https://github.com/farhoodlabs/printer-kevin/issues/64) tracks the bevel marks. Check finish on the next needed lid, plus the 19 open cells, eight bridge steps and tie bridges. | Fit four M3×16 socket screws from inside. Check exhaust wiring, lift past the base grille, baffle and any endstop hardware. |
| **HOLD** | `front-case/kevin-front-case-top.sc` | Check the 4010 land, four external hex seats and screw recess. | Check the lower fan position against the Pi, plugs and wire exits. |
| **HOLD** | `front-case/kevin-front-case-bottom.sc` | Inspect the four 13 mm bevelled feet, Ø6.8 mm rings, Ø3.4 mm bores and square nut bridges. | Verify access under the screen support with the reamed Pi, actual DIN 562 nuts and M3×10 screws. Check the lower screen nut path beside the joined foot. |
| **HOLD** | `front-case/kevin-front-case-bottom.stl` | [#53](https://github.com/farhoodlabs/printer-kevin/issues/53) covers the Pi fit failure. [#62](https://github.com/farhoodlabs/printer-kevin/issues/62) covers the four Pi and three lid nut roofs. | Check Pi, screen and lid hardware in assembly order, including the buried M5 and SD access. Verify the 24 V pair at the tie-down. Buck converter fit and mounting are deferred. |
| **HOLD** | `front-case/kevin-front-case-top.stl` | Check seam flatness, grille webs, two bridge layers over each 4010 nut and split post. | Fit four M3×16 socket screws from inside, check baffle, wires, plugs and screen wedge, then remove the lid. |
| **FIT PRINT ONLY** | `screen-mount/kevin-screen-plate-A1-mini.3mf` | Stuart, black PETG, 0.20 mm, six walls, no supports. | Check standoff engagement, both screw lengths and DSI folds. |
| **HOLD** | `screen-mount/kevin-screen-plate.stl` | Inspect the wedge, thin edge, recessed seats and two upper tool holes. | Check bezel, all four standoffs, both screw lengths, thread engagement, DSI bend and service path. |

## Toolhead and driver cooling

| Status | File | Printability concern | Assembly check still needed |
|---|---|---|---|
| **HOLD** | `eva-fbs-9mm/kevin-fbs-9mm-backplate.sc` | Native 1 mm landing and 45° lead-in. | Check the bridge underside and grabber travel. |
| **HOLD** | `eva-fbs-9mm/kevin-fbs-9mm-panel-right.sc` | Matching 0.30 mm relief. | Verify access to the screw above the opening. |
| **HOLD** | `eva-fbs-9mm/kevin-fbs-9mm-backplate.stl` | Bambu warning cleared. Check the 13.6 mm pocket bridge and small rack teeth. | Measure slider travel, belt grip and tracking under tension, screw seating and duct seal. |
| **HOLD** | `eva-fbs-9mm/kevin-fbs-9mm-panel-left.stl` | Inspect clip roots and the 0.30 mm relief. | Check actual installation and removal around the chain mount, wire bundle and blower. |
| **HOLD** | `eva-fbs-9mm/kevin-fbs-9mm-panel-right.stl` | Inspect clip roots and the recessed edge. | Check housing engagement, screw access and moving belt clearance through travel. |
| **HOLD** | `skr2-driver-fan-clip/skr2-fan-clip.stl` | Nominal zero clearance on the heatsink width and tight nut recesses. | Check fan screws, heatsink grip, retention when warm and cooling with this exact revision. |
| **HOLD** | `skr2-driver-fan-clip/skr2-fan-duct.stl` | 2.6 mm nut slots between 1.2 mm skins and thin duct walls. | Check nut insertion, fin clearance, retention, fan alignment and cooling independently of the clip. |

## Power supply and camera

### PSU print history

**2026-12-30.** The owner started the [rear PSU shell](psu-mount/#short-rear-housing) with two thin square nuts and cancelled it to prioritize the X motor block. Fit is pending. The IEC face mesh is unchanged.

**2026-12-29.** Both arms printed. The owner reports M6-sized holes. The earlier
entry incorrectly assigned the prints to the Ø5.5 mm files. The submitted plate
has not been matched to either pair of hashes. The recessed front cap and the
earlier 71 mm rear shell with inserts are printed. The owner also confirmed
the printed 4 mm IEC face fits the shell. The frame screws, square nuts, cap joints, inlet
retention, nut seating and removal with leads attached still need a physical check.

**2026-12-28.** The owner abandoned the recessed-seat rear shell on Gru (P1S)
and scrapped the part. Its ledge started 3.6 mm above the bed. The owner cancelled the
next revision with a raised bezel. The [current pair](psu-mount/#short-rear-housing)
has a 71 mm shell and a 4 mm removable face with two 2 mm locating lips.
The old screw positions are incompatible.
The [revised cap joint](psu-mount/#cap-fastening-hold) uses M3×16 screws and side-fed
square nuts at both ends. The earlier printed arms have smooth pilots. The revisions
keep the [M5 frame mounting locations](../docs/frame-geometry.md#y-belt-beside-the-psu).
Keep each printed revision in the table when the geometry changes.

| Part and revision | Print status | STL SHA-256 |
|---|---|---|
| Earlier front arm, Ø2.8 mm pilots | Printed | `ca053625976f53144dfaf63face890a04e6a0d30b96d93048187ca7beaa1ef37` |
| Earlier rear arm, Ø2.8 mm pilots | Printed | `69e06c74078d8e973045c0998cb7e457eb592e92e54022161bcaf574bd6da949` |
| Earlier recessed front cap | Started, outcome unknown | `554eebf2c02ea1586a44b268f05982ec205343e5c0753dcd6f008ac4659ef4ca` |
| Earlier plain front cap | No print reported | `cab5fa4f25f8c3ef33af1727899c82d78c9ac91e675c86080c6d466a3b227f8a` |
| Front arm, side entry, 47 mm | Unprinted | `36a68da8adae29739cbe295cc8794a56a8b7a4dd23d17f6cca348f1a28c28ce8` |
| Rear arm, side entry, 47 mm | Unprinted | `508f370e583f541127786e9455e853887128074cf724154d16ea7c0fbbf3115e` |
| Front arm, side entry, 50 mm, Ø6.4 mm on Stuart (A1 mini) | Started, outcome unknown | `2cff35ccb20954011d680340bf3937de8ac5f387c59dad7e6272bd69a0a2349d` |
| Rear arm, side entry, 50 mm, Ø6.4 mm on Stuart (A1 mini) | Started, outcome unknown | `de3fe0c782db242a14b58ece33998ddc7cac525d43e7311c3dc118fe2ebf75e8` |
| Matching recessed front cap on Gru (P1S) | Printed | `e419bbe750bf492a8304ec4bf16e76a5ef20fc9b09980a57cf61e62e13fe4d3e` |
| Superseded plain front cap | Unprinted | `86f8a837e4744a2851ed169c5b13edffc37653546614a1271f819b7722e2468d` |
| Superseded short rear cap, open skirt | Unprinted | `dd75e3dd25cfe2d924641727d88e5df757a4cc53dbda1142e3f233a5153d7d86` |
| Superseded plain rear cap with closed return and recessed removable panel | Unprinted | `bb11eea02b1155747a120bf23b9bac4087f3352482cba72dd99a5822c04541e0` |
| Failed recessed-seat rear cap on Gru (P1S) | Abandoned, scrapped | `2a0142b8ada3dc9468fb599683aa867c4672cd45f83ec1b869572f5ba9ec45d5` |
| Front arm, 50 mm, Ø5.5 mm M5 clearance | Print unconfirmed | `0c823ba3b42f130558c26129a1a085c5922b000d8e0302b5094cd64905eb039b` |
| Rear arm, 50 mm, Ø5.5 mm M5 clearance | Print unconfirmed | `dd9f1a23f26a1adf4c7d42c65c85c5be650709a53fc0168775f8fe462ed18ace` |
| Recessed F front cap, standard CAD export | Same geometry as printed | `884e3446b458fecd34ec6a4829e14a2b2ff0afbe4a24ba6b1651d41f73c3c0c9` |
| Superseded 71.4 mm rear shell with proud bezel | Cancelled | `eee3e2f7f6aa81df7a410da59d97350bfa51772fadf98c30521540fe6d512f6c` |
| Superseded 38 × 64 mm IEC bezel | Unprinted | `985b2ff42e2925aa0b0c0e1ed366811692b4341973ab9e68881d481746a29256` |
| Rear shell, 71 mm, M3 DIN 562 drop slots on 41 mm centres | Cancelled | `4d170d2963b436a29cf7a96f9afbc1dd812702618d40907d8ecff1075fcccfbb` |
| Superseded rear shell, 71 mm, two locating grooves and inserts on 41 mm centres | Printed | `f7a0cf49dbc377a0ef1f36d0d0c3b4b40f7452dda94622bde50fd692dfae944c` |
| Full IEC end face, 4 mm plate with locating lips, fit confirmed on the insert shell | Printed | `87fdf7eec131d978892f499034f56ba55b442d9876e3645cc8bc8a49cdfd6c3b` |

The front cap printed on Gru (`e419bbe750bf`) and the standard export (`884e3446b458`)
have [identical solid geometry](../tools/checks/results/2026-12-28-flat-seat-fit.txt) with
different triangulation. They represent one confirmed print. The older attempt
(`554eebf2c02e`) has no confirmed outcome.

### PSU and camera checks

The [fixed X camera](x-camera/) supersedes the riser bracket. [Fit record #54](https://github.com/farhoodlabs/printer-kevin/issues/54).

| Status | File | Printability concern | Assembly check still needed |
|---|---|---|---|
| **FIT PRINT ONLY** | `psu-mount/kevin-psu-arms-M5-A1-mini.3mf` | Stuart, black PETG, 0.20 mm, no supports. Both Ø5.5 mm arms verified. | Check actual head seating, T-nut engagement and square nut entry before loading. |
| **HOLD** | `psu-mount/kevin-psu-bracket-front-M5.stl` | Check both 6 × 2.4 mm square nut slots, diagonal and rib roots. | Load DIN 562 nuts, start M3×8 screws and check cap clearance, tools, sensor cable and deflection under load. |
| **HOLD** | `psu-mount/kevin-psu-bracket-rear-M5.stl` | Check both flat stops and flared entries at the rear end. | Check rear screw access, short cap, IEC clearance, creep and retention under load. |
| **HOLD** | `psu-mount/kevin-psu-nut-sample.stl` | Check the upper front slot, flat stop, wall and cross bore. | Try a thin M3 square nut, 2 mm flange spacer and M3×8 screw. Check tip depth, rotation and the gap to a straightedge. |
| **HOLD** | `psu-mount/kevin-psu-front-cap.stl` | Check face flatness, bevels, continuous return and screw seats. | Test both M3×16 joints on the revised front arm (#57). Check supply and idler clearances and cap removal with wiring in place. |
| **HOLD** | `psu-mount/kevin-uhp350-cap.sc` | [One-piece shell](psu-mount/#one-piece-removable-cap). Check the continuous ramp and two M3×16 seats. | Verify 25 mm forward withdrawal, tool access, cable bends and refitting. See [#60](https://github.com/farhoodlabs/printer-kevin/issues/60). |
| **FIT PRINT ONLY** | `psu-mount/kevin-psu-rear-cap-square-M3-P1S.3mf` | Gru, yellow PETG, two walls, 35% gyroid, no supports. Use the saved settings. | Check both drop slots and screw engagement with the existing panel. |
| **HOLD** | `psu-mount/kevin-psu-rear-cap.stl` | Raw mesh. A five-wall slice turned over open space at L26. | Test the inlet latch, 53 mm wired depth, insulation, lead bends and shell joints. |
| **HOLD** | `psu-mount/kevin-psu-iec-panel.stl` | Check the flat exterior, two locating lips, 1 mm inlet ledge and both button seats. | Verify both M3×8 heads and removal with the actual inlet attached. |
| **HOLD** | `psu-mount/kevin-uhp350-rear.sc` | Check the 48 mm shell extension, 4 mm full face, 41 mm screw pitch and 55 mm inlet face depth. | Remove the IEC face first. Confirm harness clearance and access to the two cap screws. |
| **FIT PRINT ONLY** | `x-camera/kevin-x-camera-mount-A1-mini.3mf` | Stuart, black PETG, four walls, 40% gyroid at 0°, no supports. One carrier. | Load the two beam nuts before the motor block. Check both chain slots, the tie path and belt travel. |
| **FIT PRINT ONLY** | `x-camera/kevin-ov5640-housing-A1-mini.3mf` | Stuart, black PETG, 0.20 mm, four walls, 40% gyroid at 0°, supports off. 71 layers. | Check that the PCB sits flat and the lead turns freely with both halves closed. |
| **HOLD** | `x-camera/kevin-x-camera-mount.sc` | Lens +8 mm, 21° forward and 12° down. | Two M5×10 fasteners and 2020 T-nuts. |
| **HOLD** | `x-camera/kevin-x-camera-mount.stl` | Flat motor side down. Two Ø4.2 mm insert pilots. | Check the inserts, carriage screws, travel and wire. |
| **HOLD** | `x-camera/kevin-ov5640-cover.sc` | Recessed upright mark. | Measure actual lens diameter and projection. |
| **HOLD** | `x-camera/kevin-ov5640-cover.stl` | Lens face down. | Check board nest and keyed wire gate. |
| **HOLD** | `x-camera/kevin-ov5640-back.sc` | 9.2 mm PCB recess and two DIN 562 square nuts. | Confirm seating, insertion and cable entry. |
| **HOLD** | `x-camera/kevin-ov5640-back.stl` | Back flat, seats open up. | Check four M3×8 screws, rear component height and tip clearance. |
| **HOLD** | `x-motor-cage-9mm/kevin-x-motor-cage-9mm.sc` | Four M5×10 screws. No rail stop, chain pads, M3 bores or nut pockets. | [#76](https://github.com/farhoodlabs/printer-kevin/issues/76) The beam locates the shifted block. Check pulley reach and clearance. |
| **FIT PRINT ONLY** | `x-motor-cage-9mm/kevin-x-motor-cage-9mm-4xM5-clean-P1S.3mf` | Gru, motor face down, Inland Yellow PETG, four walls, 35% gyroid, supports off. | Load four M5 slot nuts. Check the four seats, pulley access and tracking. |
| **HOLD** | `x-motor-cage-9mm/kevin-x-motor-cage-9mm-4xM5-clean.stl` | Motor face down. Upper M5 bore and recess bridge on layers 209 and 218. | The two M3×16 screws and thin square nuts now go in the [XZ carrier](x-camera/). |
| **FIT PRINT ONLY** | `x-idler-9mm/kevin-x-idler-9mm-18p8-A1-mini.3mf` | [Stuart, black PETG](x-idler-9mm/), flat end down, socket up. | [#77](https://github.com/farhoodlabs/printer-kevin/issues/77) Confirm inner race contact, axle reach, spin and tracking. |
| **HOLD** | `x-idler-9mm/kevin-x-idler-9mm-18p8.sc` | Linked housing with 18.8 mm throat. | CAD source only. |
| **HOLD** | `x-idler-9mm/kevin-x-idler-9mm-18p8.stl` | Verification mesh. | Use the reviewed Bambu project above for the fit. |
| **HOLD** | `x-idler-9mm/14mm_idler_9mm_v1.3mf` | Original [14 mm pocket](x-idler-9mm/), 9 mm belt. Check flat face and axle bore roofs. | [#77](https://github.com/farhoodlabs/printer-kevin/issues/77) Ø17.8 mm flanges can rub at 0.10 mm offset. Check shims, axle reach, free spin and tracking. |
| **HOLD** | `x-motor-cage-9mm/x_motor_cage-9mm-dan-cernogorsky.stl` | Unmodified reference for the cage. | Source only. |

## References, personal copies and CAD

| Status | File or scope | Required review |
|---|---|---|
| **HOLD** | `eva-fbs-9mm/reference/plate.stl` | Source in assembly coordinates. Verify revision, units, duct and carriage interfaces. |
| **HOLD** | `eva-fbs-9mm/reference/left.stl` | Source only. Verify left clip geometry, interference and placement. |
| **HOLD** | `eva-fbs-9mm/reference/right.stl` | Source only. Verify right clip geometry, interference and placement. |
| **HOLD** | `psu-mount/ratrig-y_idler.stl` | Original reference only. Check actual idler, frame datums and fastener access. |
| **HOLD** | `psu-mount/kevin-uhp350-reinforced.sc` | Source for both revised brackets and the upper pocket sample. Verify the four flange seats and the four cap seats with their respective hardware. |
| **HOLD** | `y-chain/kevin-y-chain.sc` | Existing foot fits. Check the installed 12-link chain for cable slack and end fitting clearance at both Y limits. [Rear lid access is an accepted tradeoff](y-chain/). |
| **HOLD** | [`cad/kevin-printer.sc`](../cad/) | December 30 assembly. Check frame access, Y travel, wiring and fit. All installed and hidden components remain on hold. |
| **HOLD** | `cad/references/kevin-2510-references.sc` | Four driver fan references. Verify actual hole pitch, screws, nuts, rotor and wire clearance. |
| **HOLD** | `cad/references/kevin-4010-references.sc` | Two lid fan references. Verify actual bodies, fasteners, inlet clearance and cable routing. |
| **HOLD** | Personal recessed F-mark caps | Check both 0.8 mm recesses, the front bridge, the rear side wall and both sets of screw seats. |
| **HOLD** | All personal assembly packages and every component, alternate, derived file or duplicate | Check each against its own physical counterpart. Do not inherit approval from any other revision. |

## Required evidence for each design

1. Identify the exact file, revision, material, printer, nozzle, profile, real hardware dimensions
   and mating parts. Record prior failures and the proposed correction.
2. Inspect actual layers for unsupported starts, bridges, sag into pockets, wall continuity, warp,
   first-layer spread, layer strength, hole size and any trapped support. Estimate time and material.
3. Before committing to a whole part, validate representative tight features in their actual orientation
   with the same local walls, roofs and obstructions. Measure the result. Demonstrate insertion by
   hand, alignment, retention, screw engagement and removal. A loose nut in an empty CAD cavity is
   insufficient. If it fails, stop and record where.
4. Demonstrate full assembly and disassembly in sequence with the intended tools, components and
   wiring. Check reach, visibility, fastener length, service access, full travel, heat, vibration and
   sustained loads where applicable. Record the physical result for that exact revision.
5. Keep the hold until the evidence is reviewed and the individual part is explicitly released.
   No script or slicer clears a hold. Record sample fit separately from full assembly results.

Run `python3 tools/print_hold.py` from the repository root to check the labels without rebuilding
anything. The custom binary STLs also carry a warning in their headers. Most slicers do not display
STL headers. The four original source meshes keep their supplied headers. This register applies even
if a file is copied or renamed or its metadata is lost.
