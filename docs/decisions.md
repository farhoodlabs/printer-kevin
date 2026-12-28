# Decision record

> [!CAUTION]
> **PRINT HOLD — ALL PARTS. DO NOT PRINT.** Treat every design and variant as suspect.
> Extensive printability and hands-on assembly validation are outstanding. This overrides all
> earlier print advice, CAD checks, slicer results and reports of a part being fitted.
> [Individual holds and required tests](../parts/README.md)

What was decided for kevin, who asked for it, why it went the way it did, what was rejected on the way, and what
each claim rests on. Started 2026-12-26 for an outside audit and updated through 2026-12-28. It covers the
move to the SKR 2, the two electronics cases, the screen, the driver cooling, the camera, the power supply
mount and the combined FBS backplate. Earlier work on kevin is in [`notes.md`](notes.md) and is listed in the table at the end, not argued again
here.

Dates are local, as in the commits. "The owner" is the machine's owner; words in quotation marks are theirs.
Almost everything here was drawn and checked by Claude (an AI model) working with the owner, who reviewed
pictures and printed parts. Treat every "checked" as "checked in a model by the same hand that drew it" unless
the entry says the machine itself was looked at.

## Print hold for all parts, 2026-12-27

The owner reported front Pi screw and nut fit failures, difficult rear nut insertion and about ten hours of wasted printing.
The prior recommendation for the lid is withdrawn. The [register](../parts/README.md) covers every
design, including parts that have already been fitted. Historical status words below describe past
work only. Future design work should use editable SolidCraft features. Keep the existing scripts
for reproduction, checks and export metadata.

## How to audit this

**1. Rebuild the held files.** `python tools/verify.py <out-dir>` rebuilds every part using
`solidcraft-cli` and Python. All 22 outputs matched their local STLs byte for byte on 2026-12-27
([result](../tools/checks/results/2026-12-27-verify.txt)). Python 3.14.8, numpy 2.5.5, trimesh 5.2.6,
manifold3d 4.0.0, shapely 2.2.0. Another manifold3d or trimesh version may give the same shape with other bytes;
the script then says "same mesh".

**2. The clash checks can be run again.** The scripts behind every "checked in the model" are in
[`tools/checks/`](../tools/checks/), with dated results and input requirements. The main PSU check runs from
the repository alone. The separate rear fit check uses the original external cover and optional accessories.

**3. The reasons were written down at the time.** Each change went in as its own pull request with the reason in
the commit message and the PR text: here #1 to #21, in `farhoodliquor/printer-configs` #16 to #30 for this
period, in `farhoodliquor/printers` #10 and #11. The table at the end maps them to the entries below.

**4. What this record cannot show.** Printing a part alone does not establish fit.
See [Open and unverified](#open-and-unverified) for the remaining checks.

### Status words

| Word | Meaning |
|---|---|
| **On the machine** | Fitted or configured on kevin and seen working by the owner, the printer's camera or its logs |
| **Printed** | The owner printed it; fit as reported by them |
| **Model only** | Drawn and checked with boolean overlaps against a model of the machine. Nothing printed |
| **Assumed** | A number or position taken from a file or a reading, not measured on kevin |

### What every model check rests on

The frame, belt, carriage and bed are from Squirrelbrain's machine model (Printables 310673), read with
`tools/stepbox.py` and written up in [`frame-geometry.md`](frame-geometry.md). Kevin's SolidCraft
assembly adds the spool holder and, on 2026-12-28, the [three-hole Y chain](../parts/y-chain/).
The source carrier has ten links. Keep this as a reference pose pending confirmation of the actual
count and rear reach (#65).
Only the owner has measured the hardware. A clash check here measures shared volume. It says nothing about printed
tolerances, wire bend radius or stiffness unless the entry says so.

### Rear lid access, 2026-12-28

The owner accepted the obstruction to a straight lid lift to keep the printer's footprint
small. [#66](https://git.farh.net/farhoodlabs/printer-kevin/issues/66) is closed. Keep the
existing mount and lid. Revisit seating if the physical parts show a fit problem.

## Standing instructions that shaped the rest

These came from the owner over the period and were applied to every part.

| Instruction | Where it came from | Effect |
|---|---|---|
| The repository is public: "nothing secret" | 2026-12-25, on creating it | No host names, addresses, user names or credentials in any file |
| Parts of unknown licence stay out; a CC BY-ND part may not be passed on changed | Each Printables page, read 2026-12-25 | The camera's old arm, the DIN holders and Aldoale's supply supports are named, not included. New parts are drawn from scratch round them |
| Prefer thin square nuts for side insertion and hex nuts when loaded from the opposite face. Use heat-sets selectively when they solve a real access, retention or service problem. | Owner, clarified 2026-12-27 | Check the loading path, tool access and retention on each joint. Keep simple joints simple. |
| kevin's own parts are PETG | 2026-12-21 | No ABS shrink allowance in any part here |
| No supports | Throughout; sharpest on 2026-12-26 | Every part is drawn for one print orientation; see P8 |
| Match the neighbours: Squirrelbrain's and Rat Rig's style | 2026-12-25 ("quality matching aesthetics") | Cases follow his exterior. The PSU cap follows the idler's front facets |
| kevin is black and yellow | 2026-12-24 | Pictures, KlipperScreen theme |
| Measure in the files before asking | 2026-12-24 ("if i have to answer all these questions from the same files") | Frame positions are read from the model, and said to be so |

## Repository

**R1. A public repository for kevin alone** (2026-12-25, **done**)
- Asked: "create a repo on git.farh.net under farhoodlabs called printer-kevin and put what we're doing for kevin
  in there, make it detailed about the pieces we use and what you know about the build, nothing secret".
- Decided: notes, frame measurements and kevin's own parts with their scripts. Third-party files are linked.
- Why not everything: licences (above), and the owner's other machines are not kevin.
- Left open: the notes exist twice, here and in `farhoodliquor/printers` `docs/kevin.md`. The owner has not said
  which is the home.

**R2. Every part carries its source script and is rebuilt from it** (2026-12-25, **verified**, see audit step 1)
- Why: a mesh edited by hand cannot be checked or changed later. Each `build.py` holds the numbers with a comment
  on where each came from.

**R3. Checks and their results are in the repository** (2026-12-26, **done**)
- Asked: "make sure everything we've done is documented and that the logic on why is too in a decision record
  somewhere so i can audit our work".
- Before this the checks were run from a scratch folder and only their conclusions were written in the READMEs.

## Electronics and firmware

The config is in `farhoodliquor/printer-configs`; numbers and method are in [`notes.md`](notes.md) under the
headings named.

**E1. BTT SKR 2 in place of the SKR Mini E3 V3** (owner's plan 2026-12-22/23; config 2026-12-24, PR #17, **on the
machine**)
- Why: driver cooling for the new 2.0 A motors on X and Y. The SKR 2 was the owner's spare, has a heatsink on
  each driver, and its drivers sit better for cooling in this case. It replaced an earlier plan for an SKR Pico.
- Evidence: config loaded in Klipper's batch mode against the new firmware before use. Notes: "Planned hardware
  changes", "Wiring, per config".

**E2. No power relay** (2026-12-24, PR #17, **on the machine**)
- The owner removed it. The Moonraker power device and button power-on action were removed at the same time.
  The shared power-off macro acts only on printers configured with a relay.
- **2026-12-27.** The owner dropped the proposed relay. The front base now has a continuous 4 mm floor
  in place of the four posts and blind bores. The Pi, lid, cable entry and tie-down are unchanged.
  No relay hardware, GPIO assignment or remote power command is required. The SKR 2 input and supply
  load checks remain open independently of the switching decision.

**DC distribution** (2026-12-27, planned)
- The owner wants 24 V at both cases. The front case will house a 24 V to 5 V buck converter
  for the Pi. Its 5 V output stays inside the front case. The rear SKR 2 takes 24 V.
- Allow one supply and return pair at each case for the clearance checks. The branch point,
  harness and protection are still open in [#25](https://git.farh.net/farhoodlabs/printer-kevin/issues/25).
  The converter mount is deferred. The case geometry stays unchanged.

**E3. X direction: changed, then put back** (2026-12-24, PRs #18 and #19, **on the machine**)
- A mistake and its correction. X looked as if it homed the wrong way, so its direction pin was inverted. The real
  cause was the stall threshold: X stopped after 1.2 mm and the back-off moves carried it left. With the pin
  inverted X homed into the Z column. Reverted; the threshold was fixed in E4.

**E4. Stall thresholds measured, not carried over** (2026-12-24, PR #20, **on the machine**)
- X 110: three homes from 30 mm per value; 150 stopped early, 130 and 110 reached the end, 70 ground. Y stays 145.
  Notes: "Sensorless homing".

**E5. Speed limits from ladders with a step of margin** (2026-12-24, PRs #21, #23, #24, **on the machine**)
- X/Y 500 mm/s and 10000 mm/s²: Y, which carries the bed, lost steps at 600/12500, and Klipper shares the limits.
  Z 80 mm/s and 3000 mm/s²: clean to 100/5000 with a probe after each step, slipped at 120/6000; the margin is
  larger because a Z slip drives the nozzle at the bed. Notes: "Limits and geometry".

**E6. X/Y current 1.7 A, by way of 1.2 A** (2026-12-24 to 25, PRs #17, #22, #30, **on the machine**)
- 1.7 A is the owner's figure for the 2.0 A motors. Without a fan the Y driver reported over-temperature while
  holding still, so it ran at 1.2 A (the owner's no-fan figure) until the fan clip (F1) was on, then went back.
- Left open: PR #30 asked for the driver flags to be read during a shaper sweep at 1.7 A. The fan clip's README
  records that the test passed with one of its two prints fitted, not which.

**E7. Pi's UART and Katapult instead of USB** (2026-12-24, PRs #25 to #27, **on the machine**)
- Asked: "the skr2 uses an old usb a port and cables for that suck, so i'd rather run uart and ... katapult".
- Why Katapult: the Pi and the board power up together, so a bootloader that needs a power cycle takes the host
  down with it.
- 500000 baud: at 250000 a load test peaked at 68% of the link; the owner asked "any reason not to run 500?";
  both ends divide it exactly and the wires are short and twisted. Notes: "SKR 2 firmware and host link".

**E8. Fan headers as found, not as assumed** (2026-12-24, PR #28; 2026-12-25, PR #30, **on the machine**)
- Each header was driven alone while the owner named the fan that turned. The config had the part fan and the lid
  fan swapped. From 2026-12-25 the driver fan shares the electronics header, which therefore runs at full power.

**E9. Bed limit 100 °C** (2026-12-23, PR #16, **on the machine**)
- Nothing on kevin prints above 80 °C, and insulation rated 120 °C is planned under the heater.

**E10. Screen software** (2026-12-24, PR #29; `printers` #10 merged, #11 open)
- KlipperScreen for the Waveshare 4.3" DSI screen, in Moonraker's update manager. Touch needed the legacy
  `rpi-ft5406` driver; that note is `printers` PR #11, **still open**. Notes: "Screen and KlipperScreen".

## Cases

**C1. A second case at the front for the Pi; the rear case for the SKR 2 alone** (2026-12-25, **model only**)
- Asked: "could you design a case like the squirrelbrain one that mounts in the front of the frame for the pi?
  leaving the whole rear case for the skr2?"
- Why two: the owner's layout, the Pi at the front and the SKR 2 alone at the rear. The
  corner in front of the cross piece is the mirror of the corner behind it, so his outside fits there.
- Copied exactly from his parts: outside, seam height, bevels, the three M5 positions, the baffle seat. Measured
  from his files, nothing of his mesh reused. Licence follows his, CC BY-NC-SA.

**C2. Pi on fixed posts, right side up; his Pi mount dropped** (2026-12-25, PR #3, **model only**)
- The owner: with all the Pi's cables inside, "what is using the squirrelbrain pi mounts even doing for us?"
- Also from the owner the same day: no divider between relay and Pi ("it's just 24v dc"); no bump-out past the
  leg; a 5 V fan at the back fed from the Pi's supply; air in through the floor, so no vent slots in the front
  lid (PR #2); the thin corner by the idler squared and bevelled.

**C2a. M3 fasteners for the owner's reamed Pi** (2026-12-27, **HOLD**)
- The owner confirmed that both the screws and nuts failed to fit the printed Pi posts. The print
  revision is unknown. The front base at `37947a3` still has M2.5 mounts. [#53](https://git.farh.net/farhoodlabs/printer-kevin/issues/53)
  tracks the change to M3 and physical checks.
- The four posts retain their 58 × 49 mm pattern and 17.3 mm board seat. The base has Ø3.4 mm
  passages for M3×10 socket screws. Side entry calls for thin M3 DIN 562 square nuts. One upper screen
  block restricts overhead access. See the [fit checks and insertion sequence](../parts/front-case/README.md#pi-m3-mounts).
- The native SolidCraft file embeds the earlier shell. The build exports that design directly.
  Confirm the actual board, screw heads, nut slots and driver access before any release.
- [#62](https://git.farh.net/farhoodlabs/printer-kevin/issues/62) covers the four Pi pockets and three
  lid fasteners in the front base. All seven reuse the rear split-post seat, stop, flare and stepped roof.
  The straight entrance extends another 3.1 mm on the Pi and 1.1 mm on the lid blocks. Removing the Pi lip lets the nuts
  slide in flat. Keep the base level until the screws engage. The lid and tilted screen mounts are unchanged.
- The Pi mounts follow the SKR 2 design with 13 mm square feet, 1.5 mm corner bevels and Ø6.8 mm
  integral washers. The Pi keeps its 3 mm spacing above the shoulder. The foot at X19.1 Y91 joins
  the lower screen support. All four original screen screw and hex nut paths clear in the model.

**C3. Rear case: openings the first drawing lost** (2026-12-25, PR #7, **model only**)
- The owner: the corner cutout by the Z riser is needed for cables; the lid fan belongs nearer the Z motor; the
  half-moon openings a quarter larger; a notch for the Y motor's wire.

**C4. Every fastener looked at again** (2026-12-25, PR #7, **model only**)
- Asked by the owner. Found: every nut pocket was turned 30° from the way a nut slides in and stopped it 0.3 mm
  short of its hole; three nut slots opened where no nut could be pushed in. All corrected.

**C5. Lid screws in solid blocks, split at the seam** (2026-12-25, PRs #10 and #11, **model only**)
- The owner: "posts for screws sticking off in to neverland with almost no meat and a nut insert slot", and "no
  reason that pole cant be split in the middle and half in each part of the case with the nut still in the
  lower".
- Each lid nut now sits in a 13 mm block with 3.6 mm of plastic either side.

**C6. Rear case bottom printed** (2026-12-26, **printed**)
- The owner reported difficult hex nut insertion in the rear base at `eca67fa`. All eight bores
  measure Ø3.4 mm. The four board slots have a 0.5 mm entry step. The revision at `37947a3`
  removes that step and still needs a physical check in [#31](https://git.farh.net/farhoodlabs/printer-kevin/issues/31).

**C6a. Wider SKR 2 mounts with raised washers** (2026-12-27, **HOLD**)
- The owner requested wider supports with integral rings. The four board mounts grew from 10 to
  13 mm square with bevelled corners. The washer contact stays Ø6.8 mm at Z9. The M3×8 screws
  reach thin DIN 562 square nuts loaded along the floor. A flat stop replaces each pointed end.
- The two bridge steps follow the 0.20 mm slice. Test the [one-post sample](../parts/rear-case/#skr-2-post-sample)
  for [#52](https://git.farh.net/farhoodlabs/printer-kevin/issues/52).
  The nut has room to slide out until the screw starts. Check that on the physical sample.

**C6b. Rear base lid seats** (2026-12-27, **HOLD**)
- [#61](https://git.farh.net/farhoodlabs/printer-kevin/issues/61) found circular paths starting
  before the bridges over all four side slots. The revised base uses four DIN 562 M3 square
  nuts, flat stops and two 0.20 mm bridge steps. The lid and screw locations stay fixed.
  The [split-post sample](../parts/rear-case/#lid-nut-seats-in-the-rear-bottom) covers the
  narrowest entry. The owner confirmed the printed sample fits the nut. Full case assembly remains open.

**C7. Earlier rear lid review, superseded by F3.**
- The original STL had six unsupported starts at 12.2 mm. The lower fan nut pads now meet the wall.
  The slot cut stops above the nut seats. The last insert bore is cleared after the split post is built.
  That lid revision did not change the bottom or its four lid mounting positions.
- The old checks included fan hardware and nut insertion paths. They missed broken vent ribs.
  C6 remains unresolved on the physical part.
  Standard @Kevin in OrcaSlicer with supports off gave 154 layers with no warnings.
- With the baffle off, the lid clears the case and board during a lift. The reference mechanical Y
  switch intersects the lid at 3 mm lift and its bracket at 10 mm. Check whether these remain on
  the sensorless machine. The slotted lid replaces the fan clip.

## X carriage

**X1. FBS 1.1 and 9 mm GT2** (2026-12-27, **model only**)
- The owner traced the apparent fan duct mismatch to the backplate. The wide plate grew to
  57.2 mm across the FBS interface and intersected the cable covers. The FBS plate retained the
  44 mm duct interface but obstructed the wider belt and grabber.
- The [combined part](../parts/eva-fbs-9mm/) keeps the existing FBS duct and blower housing.
  A new middle section carries the belt return, rack and sliding grabber. Both covers are relieved.
  The M3×40 and square nut move 1.65 mm toward the rear. The upper M3×35 heads seat 0.5 mm farther back.
- [Fit results](../tools/checks/results/2026-12-27-eva-fbs-9mm.txt) cover the machine exports and
  the rerouted belt backing. The no-support target for the grabber pocket remains unresolved.
  Belt teeth, physical tension, motion limits and input shaping remain to be checked.

## Driver cooling

**F1. A clip on the heatsinks, friction only** (2026-12-25, **printed and on the machine**)
- Asked: "fitting this fan sucks ... can it just like clip onto the heatsinks?" Heatsink size from the owner:
  9 wide, 8.5 across the fins, 11 mm tall.
- Corrections from the owner while it was drawn: no latches ("it's friction fit"); M3 hardware; the first nuts
  were not captive (they sat on the fan's own face). A ducted version followed ("you could have made a better
  channel").

**F2. Three 25 mm fans inside the rear lid, superseded by F3** (2026-12-25, PRs #4 to #6)
- Asked: "i want something more custom built than the clip on, we have the fresh air source right there, we cant
  mount 2-3 2510 fans there in the lid pointing at the steppers?"
- The earlier design used three 45° shelves behind a slotted chamfer with one lid harness.
  The aperture and upper bore cuts extended through the roof. The layer-start check missed
  severed ribs that began on the bed. See [#58](https://git.farh.net/farhoodlabs/printer-kevin/issues/58).
- The model's heatsink height was corrected from 20 to 23.6 mm above the board in doing this.

**F3. Four upright 2510s on the base** (2026-12-27, **model and slice only**)
- The owner proposed a carrier rising from the floor, diagonal screws from the board side,
  rear-loading hex nuts and a black centre section. The base now carries a ledge, five
  dividers, four seven-cell grilles and eight hex seats. The lid clears the clipped upper
  corners and keeps the exhaust.
- On 2026-12-28 the owner reported marks where the old vents were filled. The centre bevel
  started 0.43 mm early along the top. Both faces now match the adjacent sections in SolidCraft.
  The owner is keeping the printed lid. The corrected revision remains unprinted.
  [#64](https://git.farh.net/farhoodlabs/printer-kevin/issues/64)
  tracks the finish on the next needed lid.
- Moving the SKR 2 12 mm toward the cross piece kept the outside envelope and gave the
  modelled plugs 6 mm to the nearest head. Wire turns, real frame tolerances, two-screw
  retention and cooling need testing. See [assembly order](../parts/rear-case/#hardware-and-proposed-assembly-order)
  and [checks](../tools/checks/results/2026-12-28-rear-case-fans.txt).

**F4. Matching hex grilles on both 4010 lids** (2026-12-27, **HOLD**)
- The corner hexes recess the nuts by 2 mm. They remain accessible from outside. Each
  M3×16 socket screw now starts inside. Its nominal tip sits 1 mm below the exterior.
- A 4 mm internal land provides room for a 2.6 mm bearing wall under the nut in a
  4.4 mm recess. Both fan positions move 4 mm inward. The 32 mm hole patterns stay put.
- See the [paired grilles](../parts/rear-case/#lid-exhaust) and
  [fit limits](../tools/checks/README.md#front-and-rear-lid-fans).

## Screen

Five designs. The first three were rejected for the same reason: each hung the screen on a finished case.

| # | Design | PR | The owner's verdict |
|---|---|---|---|
| S1 | Bracket on the case's front wall, screen at 45° | #7 | "definitely not designed around the load" |
| S2 | Bracket redrawn to carry a press on the glass into the floor | #8 | "chonky", "nowhere near as elegant as that arm i showed you" |
| S3 | Arm on the Y idler's two M6 bolts | #11 | Rejected with the others |
| S4 | Case started over: a console on the bottom half, screen at 45° | #12 | "Hanging way off the front like that is gross" |
| S5 | **Screen set into the case's front, leaning back 25°** | #13 | Not yet given |

**S5 in detail** (2026-12-26, **model only**)
- The case has no front wall; the screen's plate, the LCD and its printed front frame close it. The foot is
  0.6 mm behind the idler's face, where S4 reached 44 mm past it.
- 25° from upright, where the mount on the machine now is 45°: a flatter screen is a deeper case. Each 5° adds
  about 6 mm at the foot, and 45° would put it 28 mm past the idler again. The cost is that it is read from in
  front and above; the panel's viewing angle is 160°, which the owner asked about.
- The ribbon stays inside, across GPIO pins 13 to 26. That is clear of kevin's wiring only if the filament
  sensor's 3.3 V is on pin 1 and nothing is on GPIO27 (the owner asked whether pins had to move: no).
- A notch left over from S1 for the ribbon was found by the owner and removed (PR #14).
- Evidence: [`front-case-and-screen`](../tools/checks/results/2026-12-26-front-case-and-screen.txt). Two of its
  lines are not zero: the cross piece against the bottom (34.84 mm³) and the lid (5.56), and the cast corner
  against the lid (800.22). Until 2026-12-26 these were only explained, not tested. Tested that day
  ([`frame-artefacts`](../tools/checks/results/2026-12-26-frame-artefacts.txt)): the first is a film 0.024 mm
  thick over the face the case and the cross piece share, from rounding the frame's position; the second is the
  convex hull that stands in for the cast corner, since Squirrelbrain's own lid, placed on his own model, shares
  802.06 mm³ with the same hull in his corner. Neither is a clash.

## Camera

**K1. An adapter for the C920, not a changed arm** (2026-12-25, **model only**)
- Asked: how to modify the 3DO camera's arm for a C920 or C930e. The arm ends in a GoPro-style hinge, so a small
  part between that hinge and the camera's tripod thread does it and the arm needs no change.
- **Known weakness, found 2026-12-26:** the 1/4" bolt is held so that it cannot turn, so the camera is screwed
  onto it and faces wherever the thread stops. Not corrected.

**K2. Arm on the Y idler's front bolts** (2026-12-26, PR #15, **model only**)
- Asked: something like DJ_Designs' arm, optional, for either camera, on the idler's front holes, with a place
  for the wire. His arm bolts to the idler's side, where the front case now stands.
- Two pegs for spare cable were asked for, drawn, then dropped by the owner ("ugly", PR #16).
- Evidence: [`camera-arm`](../tools/checks/results/2026-12-26-camera-arm.txt).

**K3. The camera on the power supply's cap instead** (2026-12-26, see P7, P8 and P12)
- K2 is kept in the repository as the other way. Which one the owner will use is not decided.

## Power supply mount

**Current design, 2026-12-27, model only.** See [parts and assembly](../parts/psu-mount/).

**P10. Reinforce both arms and align the visible endcaps.**
- The owner questioned the arms' stiffness and asked for the PSU to start level with the Y endcap.
  Each bracket now has a 4 × 4 mm diagonal in its first 4 mm of print height. The middle rib has
  3 mm fillets. The brace fits below the 15 mm sensor lane. This supersedes P4. Stiffness in
  printed PETG remains unmeasured.
- The cap aligns at Z 0 and 66.5 with the idler. The supply sits inside it at Z 2.1–64.1, 47 mm out
  from the extrusion. Moving it forward to Y 91 restores its earlier fore-aft position. The M6
  axes stay at Z 15 and 45. The outer plates have four end-fed M3 nut pockets.

**P11. One-piece removable cap and recessed mark.**
- The owner wanted the adjacent idler's chamfers and side access like the rear. The hollow cap mounts
  with two M3×18 screws from the front. The owner chose the removable nose to eliminate
  the door's 1.27 mm corner (#60). On 2026-12-28 both cap variants moved to a continuous
  3.8 mm side, a 45° inner ramp and the same 7 mm exterior bevel. Pull the nose forward
  25 mm for terminal access. The separate front panel and its four M3×10 screws are retired.
- The rear panel stays plain yellow to match the cap. The owner specified the Farhood Labs F-side mark in place of the earlier gears.
  It is cut 0.8 mm into the 3.2 mm front wall to keep the face flat on the bed, all one colour.
  The public build omits the private artwork. The personal build takes a local monochrome SVG.
- The [rear fit check](../tools/checks/results/2026-12-27-psu-back-cover.txt) now includes the IEC
  support and the independent plain rear panel. The stock cover has a 0.4 mm web across each screw
  passage. Its back edge is 16.4 mm ahead of the cage's rear end. This updates P9.

**P12. Keep the removable arm as an option.**
- The original arm needs 12 mm of thread in the cap. Only the alternate cap has the two bosses
  to support that thread. The standard face stays clear. Both variants come off as one piece.
  The [mount check](../tools/checks/results/2026-12-28-removable-cap.txt) exercises both caps, the
  fasteners, the tool paths, the sensor lane, the camera sweep and print orientation.

**P13. Replace the four end-fed hex pockets on the reinforced brackets.**
- [#51](https://git.farh.net/farhoodlabs/printer-kevin/issues/51) found 0.128 mm³ of interference
  at each upper nut. The old pointed stops also obstruct a square nut. Flat stops and flared
  entries now accept 5.5 × 5.5 × 1.8 mm M3 DIN 562 nuts at the original four axes. The covers
  stay unchanged. Each M3×8 screw passes through the 2 mm flange and 2 mm bearing wall.
- The [assembly checks](../tools/checks/results/2026-12-27-psu-nuts.txt) give a 0.25 mm gap at
  every centred nut. The [sample](../parts/psu-mount/#square-nut-sample) isolates the upper front
  slot for physical validation. Loose nuts can slide out. Verify fit, clamping, access with actual
  wiring, cover removal and creep before release.

### Earlier mount decisions

P1–P9 describe the 2026-12-26 design. Its solid cap, offsets, bracket details and hardware have been
superseded. Evidence for P1 to P8:
[`psu-mount`](../tools/checks/results/2026-12-26-psu-mount.txt).

**P1. New brackets, not changed copies of Aldoale's** (PR #17)
- Asked: "it needs to move away from the Y gantry 15mm, go up 15mm, maintain clearance of the Y carriage and ADXL
  sensor".
- His supports are CC BY-ND. The brackets are drawn from scratch and keep only what lets the owner's hardware and
  his covers carry over: screw positions, plate thicknesses, the two holes in the plate's end.
- **Assumed:** where the supply hangs now. It is read from his files (his plate's top 0.4 mm under the belt).

**P2. The cap: three tries** (PRs #17, #18, #19)

| Try | What | Why it was replaced |
|---|---|---|
| 1 | A cap of my own with the idler's facets | "do a better job copying the ratrig style" |
| 2 | Rat Rig's idler itself, mirrored, logo and screw holes filled, 3.1 mm from the idler | "15mm clearance between the two ends is needed for the adxl/wire"; "why didn't you fill the unused side holes and idler cutouts?" |
| 3 | The same, not mirrored, 15 mm from the idler, every cut-out filled | Replaced by the hollow cap in P11 |

- The lesson in try 1: "match that part" means start from that part's file. In try 2 I read "minus the logo and
  any unnecessary screw holes" too narrowly and kept the belt slot, the pulley pocket and the extrusion slot.
- Rat Rig's idler is CC BY-NC-SA, so the cap and the copy of their file carry that licence.

**P3. The supply sits 11.3 mm further back** (PR #19) — *a consequence, not a request*
- A solid cap level with the idler's front leaves no room for the supply's end inside it, as tries 1 and 2 had.
  The alternative, a pocket in the cap, would have been open at the top (the supply stands 0.3 mm above the cap)
  and is the kind of cut-out the owner had just asked to have filled.
- **Not checked:** what is behind the supply on kevin.

**P4. The diagonal brace taken out of both brackets** (PR #19) — *my inference*
- The owner asked for 15 mm between the cap and the idler for the accelerometer and its wire. The accelerometer
  rides the carriage along the whole supply, so the same lane has to be open behind the cap; the brace stood in
  it. The supply's pull on the upper screws is about 1 N, so the brace carried nothing.
- **Not known:** where the accelerometer sits and how far down it hangs. The lane is clear above 33 mm.

**P5. The cap is held by two M3×35 through the front bracket** (PR #19)
- From behind, so that the cap's face keeps only the two holes the camera arm needs. Behind the cap only the end
  of the front bracket is in reach. The seat is 9.8 mm wide: the weakest joint in the mount, and said so in the
  README.

**P6. Screws into plastic for the cap and the arm, not nuts** (PRs #19, #20)
- A nut for a screw into the cap's front would need a slot from the top face, a cut-out in a cap the owner wanted
  without any. Both holes stand upright as the cap prints, so the thread is cut across the layers, not between
  them. This is the owner's second choice of fastener, not the first.

**P7. Camera arm as one piece with the cap: rejected** (PR #19)
- Asked: "can we build the webcam mount into this piece in a more seamless way than the other strategies?" I grew
  the arm out of the cap, with its hinge turned 20° toward the bed.
- The owner: "making this one piece like that is gross and the printability of it is criminal, don't be pushing
  supports on me". It printed as a 120 mm block with an arm leaning at 45°. I had called that "no supports"
  because no face was flatter than 45°. That is not what the owner means by the words.

**P8. Camera arm as its own part, lying flat** (PR #20)
- Asked: "make the camera arm removable".
- Drawn from the print orientation backward: one side outline with a straight lower edge, so it lies on that edge
  17 mm tall with the hinge pin level, and every other face is a wall or faces up. Pointed tops on the pivot hole
  and the tie slots; a heel under the hinge's round end on the side the camera never swings to.
- **Given up for it:** the 20° turn. A turned hinge cannot lie flat. The camera looks straight back from 69 mm to
  one side of the bed's centre line, as the owner's reference arm does from 53 mm. An arm standing 20° askew on
  the cap would aim it and print the same way; it is not drawn, and the owner has not been asked to choose.
- On the cap's face and not its top: by my sums a straight arm from the top to the same pivot passes about 1 mm
  under the bed's front edge. From the face it passes 11 mm away.

**P9. Aldoale's back cover on the new rear bracket** (2026-12-26, no PR of its own, **model only**)
- The owner asked for a rear view with the rear cap in it. His files turned out to be exported pulled apart: the
  back cover and side door belong 43.8 mm further forward than their files put them, the front cover 100 mm
  further back. The supports are where they belong.
- Placed so, the cover and door do not overlap the new bracket or the supply, and his two long screws line up
  with the holes in the plate's end. The cover ends 5 mm short of the Y motor cage's rear end.
- Evidence: [`psu-back-cover`](../tools/checks/results/2026-12-26-psu-back-cover.txt). **Not seen:** his IEC
  support, which would not download.

## Mistakes made and corrected

Listed together because an audit should find them easily.

| What | Corrected in |
|---|---|
| X direction inverted on a wrong diagnosis | `printer-configs` #19 |
| Notes and README said the extruder was a Sherpa Mini; it is an Orbiter 2 | #9 |
| Nut pockets turned 30° the wrong way; three nut slots with no way in | #7 |
| Lid screw posts too slim to survive a nut | #10 |
| A lid post's foot stood 1 mm out through the shell | #3 |
| Three screen mounts that hung the screen on a finished case | #12, #13 |
| A ribbon notch kept after its reason had gone, and relabelled | #14 |
| Pictures of kevin's parts in Rat Rig green | Redrawn in black and yellow, 2026-12-26 |
| Belt slot, pulley pocket and extrusion slot left open in the cap | #19 |
| "No supports" claimed for a part leaning at 45° | #20 |
| A "rear view" that showed only the new parts against boxes | Redrawn with the machine and his back cover; picture not in the repository |
| README said his back cover was unchecked after it had been checked | #21 |

## Open and unverified

The [case print history](../parts/README.md#case-print-history) records both bottoms and both lids,
including the earlier rear bevel. The [PSU history](../parts/README.md#psu-print-history) records
both arms printed and the personal one-piece cap in progress. Changing the front arm pilots
would require a revision and a reprint.
**Physical fit remains unverified** for both revised bases, the front and rear lids, the screen's plate, the camera arm on
the idler, both supply brackets, both front cap variants, the rear panel, the cap's camera arm, the C920 adapter,
the FBS backplate and the two cable covers.

**Not known about kevin:**
- Where the accelerometer sits on the carriage and how far down it hangs (P4).
- The actual PSU location, rear wiring and terminal clearances on the machine (P10, P11).
- The height of kevin's feet (the models use Squirrelbrain's 16.5 mm).
- How tall the jumper plugs on the Pi's header are, and how the screen's ribbon folds (S5).
- The physical cause of the rear case nut pocket failure (C6).
- Which of the two fan clip prints was on the drivers for the 1.7 A test (E6).

**Not decided by the owner:**
- The look of the screen set into the case (S5).
- Camera on the idler (K2) or the alternate cap (P12).
- Which repository is the home of the notes (R1).

**Known weaknesses left as they are:**
- The C920 adapter does not fix which way the camera faces (K1).
- The Pi's SD card cannot be slid out in the front case: the Pi comes off its four screws to change it (front
  case README).
- Repeated use of the threads in plastic on the removable front cap and optional camera mount (P11, P12).

**Planned by the owner, not fitted:** a 9 mm X belt and a Dragon HF hotend ([notes](notes.md), "Planned hardware
changes").

**Loose ends outside this repository:**
- `farhoodliquor/printers` PR #11 (screen touch driver) is open.
- This record was not checked against the printer itself on the day it was written: no one logged in to kevin
  for it.

**Limits of the checks:**
- `rear_case_fans.py` checks the four rear intakes, roof and lid travel with simplified heatsink
  and plug envelopes. [Assembly limits](../tools/checks/README.md#skr-2-sample-and-assembly)
  include the baffle, M6 head and wiring.
- Check scripts for designs that were replaced (S1 to S4, the first two caps, the one-piece cap) were not kept.
  Their conclusions are in the commit messages of the PRs that added them.
- Stiffness, vibration and heat are not modelled anywhere. Where a README gives a load it is simple statics.

## Pull requests, by entry

`printer-kevin`:

| PR | What | Entry |
|---|---|---|
| #1 | kevin's other mods named, with authors and licences | R1 |
| #2, #3 | Front case: no lid vents, corner bevel; Pi on fixed posts | C2 |
| #4, #5, #6 | Rear case: driver cooling stated; three lid fans; wire tie-downs | F2 |
| #7 | Screen bracket; larger wire openings; fasteners rechecked | S1, C3, C4 |
| #8 | Screen bracket redrawn round the load; power entry in the floor | S2 |
| #9 | Extruder is an Orbiter 2 | Mistakes |
| #10, #11 | Lid screws in solid blocks, split at the seam; screen on an arm | C5, S3 |
| #12 | Front case started over with a console | S4 |
| #13, #14 | Screen set into the front; leftover notch removed | S5 |
| #15, #16 | Camera arm on the idler; cord wrap removed | K2 |
| #17 | Supply brackets and first cap | P1, P2 |
| #18 | Cap from Rat Rig's idler, mirrored | P2 |
| #19 | Solid cap 15 mm from the idler; brace removed; one-piece camera arm | P2 to P7 |
| #20 | Camera arm as its own part | P8 |
| #21 | This record, the check scripts and their results | R3, P9 |

`printer-configs`, this period:

| PR | What | Entry |
|---|---|---|
| #16 | Bed `max_temp` 100 | E9 |
| #17 | Move to the SKR 2; 1.7 A; no relay | E1, E2, E6 |
| #18, #19 | X direction inverted, then put back | E3 |
| #20 | X stall threshold 110 | E4 |
| #21, #23, #24 | X/Y and Z speed limits | E5 |
| #22, #30 | X/Y at 1.2 A, then 1.7 A with the fan; fan header at full power | E6, E8 |
| #25, #26, #27 | Pi's UART through Katapult; 500000 baud | E7 |
| #28 | Part fan and lid fan on the right headers | E8 |
| #29 | KlipperScreen in the update manager | E10 |

`printer-configs`, earlier work on kevin, argued in [`notes.md`](notes.md) and in each PR, not here: #3 (renamed
from hellonurse), #5 to #7 (filament button, idle LEDs), #9 and #10 (loading for TPU), #11 (motor currents on the
old board), #12 (0.4 mm nozzle, mesh fade, and three commits made with Codex on 2026-12-18), #13 (interpolation),
#14 (workarounds removed), #15 (`TEST_SPEED`).
