# Decision record

> [!CAUTION]
> **Print hold except for the [seven first-fit plates](../parts/README.md).** Treat every design and variant as suspect.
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

The [print register](../parts/README.md) and the December 28 entries supersede earlier configuration
and release claims. The [public CAD](../cad/) links the December 28 designs.
Both public caps carry the recessed Farhood Labs mark.

## How to audit this

**1. Rebuild the held files.** `python tools/verify.py <out-dir>` rebuilds every part using
`solidcraft-cli` and Python. All 21 outputs matched their local STLs byte for byte on 2026-12-28
([result](../tools/checks/results/2026-12-28-full-face-verify.txt)). Python 3.14.8, numpy 2.5.5, trimesh 5.2.6,
manifold3d 4.0.0, shapely 2.2.0. Another manifold3d or trimesh version may give the same shape with other bytes;
the script then says "same mesh".

**2. The clash checks can be run again.** The scripts behind every "checked in the model" are in
[`tools/checks/`](../tools/checks/), with dated results and input requirements. The main PSU check runs from
the repository alone. The rear fit check uses the current shell and removable inlet panel.
The [assembly](../cad/README.md#the-file) contains the source STEP files for the printer and PSU.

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
The owner confirmed 12 moving links and a working frame foot on December 29. The assembly adds two copies of the original link and keeps both mounts fixed. Loaded cable routing remains open (#65).
Only the owner has measured the hardware. A clash check here measures shared volume. It says nothing about printed
tolerances, wire bend radius or stiffness unless the entry says so.

### Rear lid access, 2026-12-28

The owner accepted the obstruction to a straight lid lift to keep the printer's footprint
small. [#66](https://github.com/farhoodlabs/printer-kevin/issues/66) is closed. Keep the
existing mount and lid. Revisit seating if the physical parts show a fit problem.

## Standing instructions that shaped the rest

These came from the owner over the period and were applied to every part.

| Instruction | Where it came from | Effect |
|---|---|---|
| The repository is public: "nothing secret" | 2026-12-25, on creating it | No host names, addresses, user names or credentials in any file |
| Parts of unknown licence stay out; a CC BY-ND part may not be passed on changed | Each Printables page, read 2026-12-25 | The camera's old arm, the DIN holders and Aldoale's supply supports are named, not included. New parts are drawn from scratch round them |
| Prefer thin square nuts for side insertion and hex nuts when loaded from the opposite face. Use heat-sets selectively when they solve a real access, retention or service problem. | Owner, clarified 2026-12-27 | Check the loading path, tool access and retention on each joint. Keep simple joints simple. |
| PETG for frame and cases, ABS for EVA toolhead parts | 2026-12-29 | Owner confirmed EVA material. The CAD uses nominal dimensions. Verify compensation with the chosen ABS profile. |
| No supports | Reaffirmed 2026-12-29 | [Required for every print, including fit checks](../AGENTS.md#design-every-printed-part-to-print-without-supports). See P8, P23 and K14. |
| Match the neighbours: Squirrelbrain's and Rat Rig's style | 2026-12-25 ("quality matching aesthetics") | Cases follow his exterior. The PSU cap follows the idler's front facets |
| kevin is black and yellow | 2026-12-24 | Pictures, KlipperScreen theme |
| Measure in the files before asking | 2026-12-24 ("if i have to answer all these questions from the same files") | Frame positions are read from the model, and said to be so |

## Repository

**R1. A public repository for kevin alone** (2026-12-25, **done**)
- Asked: "create a repo on git.farh.net under farhoodlabs called printer-kevin and put what we're doing for kevin
  in there, make it detailed about the pieces we use and what you know about the build, nothing secret".
- Decided: notes, frame measurements and kevin's own parts with their scripts. Third-party files are linked.
- Why not everything: licences, and the owner's other machines are not kevin. 2026-12-26: "licences" was my
  reason and never the owner's; see R5.
- Left open: the notes exist twice, here and in `farhoodliquor/printers` `docs/kevin.md`. The owner has not said
  which is the home.

**R2. Every part carries its source script and is rebuilt from it** (2026-12-25, **verified**, see audit step 1)
- Why: a mesh edited by hand cannot be checked or changed later. Each `build.py` holds the numbers with a comment
  on where each came from.

**R3. Checks and their results are in the repository** (2026-12-26, **done**)
- Asked: "make sure everything we've done is documented and that the logic on why is too in a decision record
  somewhere so i can audit our work".
- Before this the checks were run from a scratch folder and only their conclusions were written in the READMEs.

**R4. One model of the bed's travel for every check, and its forward limit corrected** (2026-12-26, issue #30, **done**)
- The audit found three checks with three different boxes for the carriage and its screws, and asked for one
  model swept through the travel. The owner: "do 28 and 30".
- Building it from Squirrelbrain's model found that all three boxes, and `docs/frame-geometry.md`, had the bed
  stopping 14.8 mm short. I had stopped the carriage block at the Y idler's rear face, which is where the
  idler's bounding box begins; the idler is only that tall 20 mm further forward.
- Decided: `tools/checks/travel.py` holds the bed, the carriage plate (its real outline), the block, every screw
  under the plate and the belt mount, and how a firmware Y places them. The checks for the front case, both
  camera arms and the power supply mount use it. `carriage_sweep.py` takes it through Y -6 to 185 against every
  part drawn for kevin.
- How Y is placed: the block's travel on its rail is 191.2 mm and kevin's Y range is 191 mm, so the range is
  taken to be the rail. The nozzle in his model then sits 2.3 mm inside the bed plate at Y 0, where 2.0 mm
  would be exact. **Assumed**, not measured on kevin.
- Evidence: [`travel-from-step`](../tools/checks/results/2026-12-26-travel-from-step.txt) (every number against
  his model), [`carriage-sweep`](../tools/checks/results/2026-12-26-carriage-sweep.txt).
- Result for the screen, which is what the issue asked: nothing that moves comes within 8.0 mm of the screen's
  plate, 10 mm of its front frame or 16.8 mm of the LCD. The old claim (4.2 mm under the plate) was wrong in
  both directions: the plate is a point there, not a rectangle, and the bed goes further.
- Result for the camera arms: see K4.

**R5. The SolidCraft design is in the repository, whole** (2026-12-26, PR #49, **done**)
- The owner: "you didn't save the solidcraft file in the repo?" The design of the whole machine had been kept in a
  downloads folder since that morning, through nine versions, and its export recipe with it.
- Why it was not here: nearly all of it is other people's models, and this repository's README said none of their
  files are in it. I wrote that sentence on 2026-12-25 and then treated it as the owner's rule; it was also listed
  among the standing instructions above. The owner: "this is not a rule".
- I then offered, and began to build, a copy with Mean Well's model replaced by an outline and Aldoale's side door
  replaced by his plain one, which has no Rat Rig logo. The owner: "why are you taking out the logo parts? no one
  asked you to do that" and "you're not the copyright police". Dropped. The design was put back and compared with
  the last version kept: the same document, the same stored files, the same built bodies.
- Decided (the owner): the design as it stands goes in `cad/`, with every third-party part in it. What may be in
  this repository is the owner's to decide. `cad/README.md` names each part's author, page and licence as its page
  showed it.
- With it: the export recipe (`cad/export-stls.ts`) and a check that reads the file as it is
  (`tools/checks/solidcraft_design.py`).
- Rejected: saving without the built model (49 MB in place of 90.6, but SolidCraft would rebuild on every open).
- What it costs: 90.6 MB, and as much again in this repository's history for each later version.
- Evidence: [`solidcraft-design`](../tools/checks/results/2026-12-26-solidcraft-design.txt): every stored file
  hashes to its name; no home-folder path, e-mail or network address in the design's text or in any stored STEP
  header; the nine parts' exports match the print files (the riser mount by 0.005 %, its holes being round in the
  design and polygons in the script; the other eight to the last digit shown). The exports are the ones made from
  these bodies earlier the same day, not new ones.
- The saved file opens (PR #50): from a folder with none of the source files beside it, 46 features, no errors,
  417 components, and the two bodies measured (`riser-camera-mount` 11,882.07 mm³, `psu-bracket-front`
  25,711.01 mm³) as in the working design. It was the first time the saved design had been opened again.
- What that test cost: I started it in the owner's SolidCraft without warning. The file holds the built solids
  but no display meshes, so SolidCraft meshed every body again on ten threads for about a quarter of an hour,
  with no way for me to cancel it. The owner had ruled out exactly this kind of load on 2026-12-25. When #49 was
  merged the outcome was not yet known, and R5 said so.

**R6. Link the current parts in the printer assembly** (2026-12-28)

- The embedded front base had a separate set of lid bore reliefs. Both printer assemblies
  now link the same M3 Pi base used to build the print file. The other case halves, fan
  references, Y chain, PSU arms and caps are linked too. The rear shell includes the IEC panel.
- The initial linked assembly used two plain caps. P23 replaced them with the recessed designs. The [assembly check](../tools/checks/results/2026-12-28-cad-sync.txt)
  covers all ten public links and 15 installed parts. R5 records the earlier snapshot.

**R7. Move Kevin to GitHub** (2026-12-30)

- [farhoodlabs/printer-kevin](https://github.com/farhoodlabs/printer-kevin) is the public
  repository. Work on `master`. The [issue tracker](https://github.com/farhoodlabs/printer-kevin/issues)
  keeps all 34 issue numbers and their open or closed state.
- The 44 pull requests merged on Gitea appear as closed issues labeled
  `merged on Gitea`. Each record links to its original merge commit, so references
  in older commits still lead to the corresponding change.
- The separate printer configuration, upstream printer files and logos retain
  their original locations.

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
  harness and protection are still open in [#25](https://github.com/farhoodlabs/printer-kevin/issues/25).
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
  revision is unknown. The front base at `37947a3` still has M2.5 mounts. [#53](https://github.com/farhoodlabs/printer-kevin/issues/53)
  tracks the change to M3 and physical checks.
- The four posts retain their 58 × 49 mm pattern and 17.3 mm board seat. The base has Ø3.4 mm
  passages for M3×10 socket screws. Side entry calls for thin M3 DIN 562 square nuts. One upper screen
  block restricts overhead access. See the [fit checks and insertion sequence](../parts/front-case/README.md#pi-m3-mounts).
- The native SolidCraft file embeds the earlier shell. The build exports that design directly.
  Confirm the actual board, screw heads, nut slots and driver access before any release.
- [#62](https://github.com/farhoodlabs/printer-kevin/issues/62) covers the four Pi pockets and three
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
- The file printed was `kevin-rear-case-bottom.stl` as it stood until 2026-12-26 (commit `eca67fa`). On assembly
  the owner found hex nuts in the slots hard to place and said a piece was wasted by a "lack of understanding of
  assembly". Square nuts were asked for, then withdrawn ("leave them hex"). In the model every slot had 26 mm or
  more of open room in front of it, which was the wrong thing to have checked: see C7.

**C7. Nut slots redrawn after the print** (2026-12-26, issue #31, **model only**)
- The audit found that the board's four slots started 0.5 mm above the floor with a square edge and 0.2 mm of
  height to spare, so a nut pushed along the floor caught. The owner: "fix 31 because it's obnoxious but i have
  printed it so the new current version is verified as annoying and the new version will be unprinted for now."
- Now: the board's slots sit on the case's floor, every slot is 3.0 mm tall and opens out over its last 3 mm.
  The hex seats are unchanged.
- Evidence: [`rear-case-nuts`](../tools/checks/results/2026-12-26-rear-case-nuts.txt). The same check run on
  the printed bottom fails at its four board seats, 3 mm out, which is the step.
- Not done: the audit's test piece and a trial with real nuts are the owner's to do. The front case had the
  same kind of slot: see C8.

**C8. The same nut slots in the front case** (2026-12-26, **model only**)
- The owner: "do the same nut slot fix on the front case". Its bottom was never printed, so nothing printed is
  superseded.
- Now, in all fifteen seats (three lid, four relay, four Pi, four screen): M3 slots 3.0 mm deep, M2.5 slots
  2.6 mm, each opening out toward its mouth. The relay's four sit on the case's floor; they started 1.4 mm
  above it.
- Decided on the way: how far each mouth opens is set by the plastic round it, so the Pi's and the screen's open
  less than the lid's and the relay's (table in the [front case README](../parts/front-case/README.md)). The
  screen's upper slots grew toward the front, as they have 1.2 mm of block behind them at the top; every other
  slot keeps the face its nut is pulled against, or moves it with the floor (relay).
- Consequence: the relay takes M3×8, not M3×6, now that its nuts are on the floor.
- Evidence: [`front-case-nuts`](../tools/checks/results/2026-12-26-front-case-nuts.txt), 0 of 15 fail. The same
  check on the bottom as it was fails the relay's four. The other front case checks give the same lines as
  before, but for the Pi lifted straight up (172.001, was 173.119) and 27 mm² more of flat overhang, the slots'
  opened-out roofs.
- Not done: the relay's posts are still drawn for the HiLetgo module (issues #22 and #29 question it).

**C9. Front lid notched round the corner plate's upper bolts** (2026-12-26, issue #28, **model only**)
- The audit found that the head of the corner plate's upper bolt (130 mm out, 45 mm up) held the lid down from
  2 mm of lift. The lid had a closed 12 mm hole over it, as his has; it had only ever been lifted against my own
  parts. The owner: "do 28".
- Lifting it against all of the frame's hardware found a second head, 75 mm up on the same plate, which stopped
  it at 11 mm.
- Decided: the lid's corner is notched through its whole height round both heads. The lid cannot leave any other
  way: the bottom's nose and the screen stand in front of it.
- Rejected: opening the hole down to the seam only, which the issue proposed and which was tried first; the
  upper head still held the lid.
- Kept as his: the cable baffle's flange is keyed into the seat in both halves, so the baffle comes out of its
  seat before the lid comes off. Documented, not changed.
- Evidence: [`case-on-frame`](../tools/checks/results/2026-12-26-case-on-frame.txt).

**C10. Front bottom: the step round the idler moved back, so that it can be put on** (2026-12-26, **model only**)
- Not asked for. The same check moved the bottom from its place and found it shut in on all six sides, with
  the bolts in or out: it had never been tested for going on. As drawn it could not be fitted to the frame.
- Decided, by me: the wall steps out round the idler 7 mm behind it, not 1 mm. The bottom can then stand 6 mm
  forward of its place beside the idler and slide back onto the corner plate's three lower bolt heads. The
  idler's two M6 on that side come out first and go back through their holes. The README has the five steps.
- **Weak:** on the way in the bottom passes between the idler's flange and the side leg with 0.3 and 0.2 mm.
  The case is his length, 139.5 mm, in a 140 mm gap. Tipping the outer end over the 20 mm leg avoids it; that is
  not modelled.
- Not done: a way on that leaves every bolt in place. It would need the walls opened under each head.

**C11. Rear case: the baffle's rear insert holes cut through the lid-screw block** (2026-12-26, **model only**)
- Not asked for. The check puts the baffle's four M3×8 in their holes: in the rear case two met plastic. The
  lid-screw block at the baffle end (C5) stands 1.5 mm in front of the seat's two rear insert holes and was
  added after they were cut.
- Decided: cut the four holes again after the blocks.
- **The bottom printed on 2026-12-26 has the closed hole.** An M3×6 fits it, or 1.5 mm more with a drill.
- Also recorded there: the rear bottom slides on with every bolt in place; the rear lid needs the baffle out,
  and the Y endstop switch off if kevin still has it.

**Current case revisions, 2026-12-28.** The SolidCraft files used for these prints derive from an
earlier shell. C7–C11 describe the December 26 branch. Its changes do not carry over automatically.
The [frame test](../tools/checks/results/2026-12-28-case-on-frame.txt) reproduces two blocked bolt
paths during front lid lift (#28) and a collision on the front base installation path (#67).
The [print register](../parts/README.md) identifies the affected files. No reprint has been requested.

**C6a. Wider SKR 2 mounts with raised washers** (2026-12-27, **HOLD**)
- The owner requested wider supports with integral rings. The four board mounts grew from 10 to
  13 mm square with bevelled corners. The washer contact stays Ø6.8 mm at Z9. The M3×8 screws
  reach thin DIN 562 square nuts loaded along the floor. A flat stop replaces each pointed end.
- The two bridge steps follow the 0.20 mm slice. Test the [one-post sample](../parts/rear-case/#skr-2-post-sample)
  for [#52](https://github.com/farhoodlabs/printer-kevin/issues/52).
  The nut has room to slide out until the screw starts. Check that on the physical sample.

**C6b. Rear base lid seats** (2026-12-27, **HOLD**)
- [#61](https://github.com/farhoodlabs/printer-kevin/issues/61) found circular paths starting
  before the bridges over all four side slots. The revised base uses four DIN 562 M3 square
  nuts, flat stops and two 0.20 mm bridge steps. The lid and screw locations stay fixed.
  The [split-post sample](../parts/rear-case/#lid-nut-seats-in-the-rear-bottom) covers the
  narrowest entry. The owner confirmed the printed sample fits the nut. Full case assembly remains open.

**C12. Earlier rear lid review, superseded by F3.**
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

**X2. FBS 1.1 and 9 mm GT2** (2026-12-27, **model only**)
- The owner traced the apparent fan duct mismatch to the backplate. The wide plate grew to
  57.2 mm across the FBS interface and intersected the cable covers. The FBS plate retained the
  44 mm duct interface but obstructed the wider belt and grabber.
- The [combined part](../parts/eva-fbs-9mm/) keeps the existing FBS duct and blower housing.
  A new middle section carries the belt return, rack and sliding grabber. Both covers are relieved.
  The M3×40 and square nut move 1.65 mm toward the rear. The upper M3×35 heads seat 0.5 mm farther back.
- [Fit results](../tools/checks/results/2026-12-27-eva-fbs-9mm.txt) cover the machine exports and
  the rerouted belt backing. The original grabber pocket lost a wall in the slice. See X3 below.
  Belt teeth, physical tension, motion limits and input shaping remain to be checked.

**X3. ABS toolhead and grabber bridge** (2026-12-29, **unprinted**)
- In Classic mode the 0.35 mm wall disappeared on eight layers, leaving the next wall to turn
  over empty space. [#78](https://github.com/farhoodlabs/printer-kevin/issues/78) widened the
  outside of the wall to 1 mm with a 45° lead-in. The matching right cover clears it by 0.30 mm.
  The pocket and left cover are unchanged. See the [ABS slice](../parts/eva-fbs-9mm/#abs-bridge-check).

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
  severed ribs that began on the bed. See [#58](https://github.com/farhoodlabs/printer-kevin/issues/58).
- The model's heatsink height was corrected from 20 to 23.6 mm above the board in doing this.

**F3. Four upright 2510s on the base** (2026-12-27, **model and slice only**)
- The owner proposed a carrier rising from the floor, diagonal screws from the board side,
  rear-loading hex nuts and a black centre section. The base now carries a ledge, five
  dividers, four seven-cell grilles and eight hex seats. The lid clears the clipped upper
  corners and keeps the exhaust.
- On 2026-12-28 the owner reported marks where the old vents were filled. The centre bevel
  started 0.43 mm early along the top. Both faces now match the adjacent sections in SolidCraft.
  The owner is keeping the printed lid. The corrected revision remains unprinted.
  [#64](https://github.com/farhoodlabs/printer-kevin/issues/64)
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

**Current choice, 2026-12-29.** The [fixed OV5640 on the X beam](../parts/x-camera/)
follows the nozzle in Z. See K14 for placement and [#54](https://github.com/farhoodlabs/printer-kevin/issues/54)
for physical fit. The riser bracket and earlier C920 hardware are retired.

**K1. An adapter for the C920, not a changed arm** (2026-12-25, **model only**)
- Asked: how to modify the 3DO camera's arm for a C920 or C930e. The arm ends in a GoPro-style hinge, so a small
  part between that hinge and the camera's tripod thread does it and the arm needs no change.
- **Known weakness, found 2026-12-26:** the 1/4" bolt is held so that it cannot turn, so the camera is screwed
  onto it and faces wherever the thread stops. Not corrected.

**K2. Arm on the Y idler's front bolts** (2026-12-26, PR #15, **model only**)
- Asked: something like DJ_Designs' arm, optional, for either camera, on the idler's front holes, with a place
  for the wire. His arm bolts to the idler's side, where the front case now stands.
- Two pegs for spare cable were asked for, drawn, then dropped by the owner ("ugly", PR #16).
- **Dropped by the owner on 2026-12-26: see K6.** Its folder, its check and its results are in the history
  (last in the merge of PR #42).

**K3. The camera on the power supply's cap instead** (2026-12-26, see P7 and P8)
- K2 was kept as the other way until the owner chose: K6.

**K4. Both camera arms were placed for a bed that stops 14.8 mm short** (2026-12-26, found by R4, **fixed by K5**)
- With the bed's travel corrected, at firmware Y 185:

  | | Arm on the idler (K2) | Arm on the cap (P8) |
  |---|---|---|
  | Arm to the bed plate | 5.0 mm | 0.8 mm |
  | Arm to a print at the bed's front edge | 10.3 mm | 6.0 mm |
  | C920 clear when leaning toward the bed up to | 15° (was given as 30°) | 15° (was given as 30°) |
  | With 2 mm more travel than the firmware allows | 3.6 mm | touches |

- Nothing shares volume inside the firmware's range, and the bed is only that far forward for Y above 180,
  past the printed area. But 0.8 mm rests on a Y range that was not measured on kevin.
- Not redrawn in that PR. Moving either pivot about 15 mm further forward would restore what was intended, and
  puts the camera that much further out in front of the machine; the owner was asked.

**K5. Both pivots 15 mm further forward** (2026-12-26, **model only**)
- The owner: "yes move the pivot the 15mm, if i hate it i'll take the camera off". Which arm was not said, so
  both were moved; which one is used is still open (K3).
- Pivot Y 186 to 201, 73 mm in front of the idler's face. Nothing else in either script changed.

  | | Arm on the idler | Arm on the cap |
  |---|---|---|
  | Arm to the bed plate at Y 185 | 10.2 mm (was 5.0) | 6.3 mm (was 0.8) |
  | Arm to a print at the bed's front edge | 15.7 mm | 11.7 mm |
  | C920 clear when leaning toward the bed up to | 30° | 30° |
  | With 2 mm more travel than the firmware allows | 9.0 mm | 5.0 mm |
  | As printed | 34.3 × 106 × 80 mm, 58 g (was 65 tall, 50 g) | 22 × 113.6 × 19 mm (was 103.9 × 17) |

- The arm on the cap had been given as 11 mm from the bed; it is 6.3 mm, not 11. Getting 11 would take a lower
  foot on the cap or more than 15 mm, neither of which was asked for.
- Evidence: [`carriage-sweep`](../tools/checks/results/2026-12-26-carriage-sweep.txt),
  [`camera-arm`](https://github.com/farhoodlabs/printer-kevin/blob/e4e37b8b576a9f8131144a880dd322bf68767854/tools/checks/results/2026-12-26-camera-arm.txt),
  [`psu-mount`](../tools/checks/results/2026-12-26-psu-mount.txt). Both still print as before: the idler arm
  with its idler face on the bed, the cap's arm lying on its lower edge.

**K6. The arm on the idler is dropped; the camera goes on the cap** (2026-12-26, **done**)
- The owner, seeing both arms drawn on the printer: "you have both camera mounts on here? why? ditch the one
  that mounts to the Y idler".
- They were both there because K3 had left the choice open. It is made: `parts/camera-arm/`, `camera_arm.py`
  and its results are removed, and the cap's arm (P8, K5) is the camera mount.
- Issue #34 (the idler arm's M8 load path and bolt sequence) has nothing left to apply to.

**K7. A second camera on the Z riser's front face** (2026-12-26, PR #44, **model only**; its shape is replaced by K8)
- Asked: a camera "kind of like" Biny's Webcam mount for V-minion (Printables 763681), "same ov5640 camera standard
  but maybe a different mount point, i was thinking the front side of the 3060 Z riser vertically pointing at the bed".
- This version kept Biny's tray and cover (Slidr's PanzerObserver) unchanged.
  A strip on one T-slot of the riser's front face replaced the original X motor
  cage mount and held the housing upright between two lugs.
- Copied from his file: the lugs' spacing (82.7 mm), thickness, width, hole, counterbore and the cable's window.
- Changed, with the reason: the axis 13.5 mm from the plate instead of 10.0, because the housing has to face along
  the plate and its corners turn on 12.55 mm; the window 0.76 mm further from the hole, for 2.0 mm of plastic round
  the counterbore instead of 1.3; the two M6 beyond the lugs, where the housing does not pass over them.
- Print orientation: lying on the riser's face, lugs up. One 8.5 mm bridge (the window's top, as on his lug).
- Rejected: leaning the housing to look down. The owner asked for it upright; it turns about its own axis only, so the
  view is level. Said to the owner.
- The cap's arm for the C920 (P8) stays: the owner said "add".
- Evidence: [`riser-camera-mount`](../tools/checks/results/2026-12-26-riser-camera-mount.txt). 0 faults.
- **Not known then:** where kevin's spool holder sits on that face, and which slot the LED strip is in. Both were
  answered the same day and the first drawing did not survive the answer: K8.

**K8. The riser camera moved beside its plate, behind the spool** (2026-12-26, PR #45, **model only**)
- The owner, answering K7's two questions: the spool holder is DJ_Designs' front-mounted one (Printables 548546), and
  "the led strip is in the side slot of the 3060 facing the bed".
- Read from DJ_Designs' file, which is in the machine's own frame: two M6 in the front face's other slot (X 160), the
  spool on two rods centred on X 185, its flange stopping against the holder 21.2 mm in front of the riser's face. A
  200 mm spool covers the slot at X 130 for 83.5 mm above and below its centre, wherever the holder is set.
- **K7's drawing was wrong for kevin:** lugs 24.45 mm from the face, housing up to 30. A spool would have hit it. It
  had been checked against the frame only; the holder's file had not been read.
- Done: same strip, same slot, same lug spacing, hole, counterbore and window. The lugs now reach sideways, towards
  the bed, and the housing stands beside the plate with its back to it: axis 9.0 mm in front of the face, 2.0 mm
  beyond the face's edge. Lugs 15.95 mm from the face, housing 16.90 at most over 0° to 25° of turn: 4.30 mm short
  of a spool's flange.
- Given up: the turn all the way round (K7). It turns free from square to the riser to 43° back; the bed under the
  nozzle is 17° back.
- Cost: the lens is 17 mm nearer the bed (the bed's near edge on the nozzle line is 44 mm away, 51° below level; K7:
  62 mm, 41°). Said to the owner.
- Rejected: keeping the housing on the riser's face (axis at X 127.5). For the same turn, 2.7 mm to the spool instead
  of 4.3, the plate cut away behind the housing, and the cable over an M6 head.
- Rejected: below the spool. With the holder as high as the Z cap allows (a 52 mm bore assumed), the spool's lower
  edge at this slot is at Z 179; above the corner plate the lugs need Z 108 to 199.
- The LED strip: its slot is in the riser's side face at Y -19 to -11; mount and housing stay at Y -1.0 and forward.
- Print orientation: as K7, lying on the riser's face, lugs up. One 5.5 mm bridge.
- Evidence: [`riser-camera-mount`](../tools/checks/results/2026-12-26-riser-camera-mount.txt), run with Biny's and
  DJ_Designs' files. 0 faults. The check now tests a spool at any height, the holder, and the toolhead's parts at the
  carriage's X limit.
- **Not known:** how high the holder sits (the fit does not depend on it), the spool's size and flatness (200 mm and
  flat assumed), what stands out of the LED strip's slot, and the camera's lens.

**K9. The camera arm on the supply's cap removed** (2026-12-26, PR #46)
- The owner: "remove the old camera mount off the front of the uhp350, cleanup unnecesary holes!"
- Done: the arm (P8, K5), its print file, its two 2.8 mm holes in the cap's front face and every check line about
  it are removed. The cap's face has no hole. The riser mount (K8) is the camera mount; K7's "the cap's arm
  stays" no longer holds.
- Left alone: `parts/c920-webcam-adapter/`. It fits any GoPro-style arm; nothing on kevin holds one now.

**K10. Compact OV5640 riser bracket** (2026-12-29, model only)

- The end tabs on the original strip extended above and below the housing. Moving the M6
  centres from 108.7 to 60 mm apart brings both heads inside the camera height. The
  bracket is 95.4 mm tall, with a continuous bevel and an open centre.
- The lower pivot has a rear opening for the wire. The previous closed window required
  threading a plug through it. The actual bend and pinch clearance still need checking.
- The adjustable tray and cover keep their 17° pose. The linked bracket, housing and
  four screws share the small translation to the actual 3060 face and slot centre.
  The original housing had two inverted marks. See K11 for the replacement.
- [Assembly checks](../tools/checks/results/2026-12-29-camera-assembly.txt)
  · [P1S slice](../tools/checks/results/2026-12-29-camera-revision.txt). No physical result yet.

**K11. Black camera and single recessed mark** (2026-12-29)

- The owner wants the camera to blend into the riser. The bracket changes color only.
  The owner confirmed the black bracket is printed.
- The modified OV5640 cover retains Biny's tray
  interface and lens opening. One 10.5 mm Farhood Labs F sits 0.4 mm below the
  lens face, upright with the cable down. The assembly links the same cover used
  for export. The faceted revision replaces the round shell with tapered ends, a 1.5 mm perimeter bevel and a 45° lens seat. Both printed successfully on Stuart. Fit awaits the OV5640.

**K12. Captive M3 square nuts and a clear cable bend** (2026-12-29, unprinted)

- K11 changed the face and kept the insert tray. Both printed. The owner requested
  a matching back and thin square nuts. The keyed pair
  traps two DIN 562 nuts under the front. M3×10 pivots engage their full thickness.
- The previous bracket spine obstructed the wire between the new outlet and lower
  slot. Moving the axis 4.25 mm toward the bed and the slot 4.05 mm leaves room
  for a trial Ø4.5 mm cable with an 8 mm bend. The two rail seats stay put.
- All three parts changed. The [installed check](../tools/checks/results/2026-12-29-camera-square-assembly.txt)
  includes the screws and nuts. Confirm the actual board, plug, wire and optical field
  when the camera arrives. Keep the spool-off installation order.

**K13. Keep the nozzle in view on the first layer** (2026-12-29, sightline study only)

- Save the [TinyCastleCreations handle](https://www.printables.com/model/1405265-ratrig-v-minion-handle)
  for a later fit to Squirrelbrain’s belted Z cap. Keep the existing cap. The linked
  model also supplies a replacement top for a lead screw. No handle has been fitted.
- The proposed high camera at frame XYZ (80, 35, 330) frames the bed but the
  Dragon blocks the extrusion point. The existing low side position also loses
  that point behind the duct or hotend. Neither is recommended for nozzle monitoring.
- A candidate front view puts the lens at (−14.5, 210, 143.2) mm, centered across
  the sheet, 52.6 mm beyond its forward limit and 45 mm above it. Aim straight
  back and 10.6° down. The [full plate sweep](../tools/checks/travel.py) needs
  about 110° horizontal and 60° vertical under an equidistant projection. Check
  the camera's actual field, crop and focus when it arrives.
- In the assembly at `32ed98d`, cast rays to the sheet 0.2 mm below the Dragon
  tip at Y −29.93 mm, moving the head from X −104.5 to 75.5 mm in 1 mm steps.
  The high and side views each cleared 0/181 rays. The front view cleared 181/181
  against the Dragon, EVA duct, front, side panels, backplate and blower. A print
  can hide the tip as it grows. The front mount and its clearances are untested.

**K14. Fixed OV5640 on the moving X beam** (2026-12-29, carrier and housing first fits added December 30)

- The owner chose a fixed lens **8 mm above the nozzle and 12° down**. The
  [XZ carrier](../parts/x-camera/) aims 21° toward the front. The 40° study
  put the nozzle near the top of the image. Lowering the lens to 4 mm
  compressed the first-layer view. The centered bed fits through Z38 in the
  assumed 160° diagonal projection. The near edge crops on taller prints.
  [Simulated views](../parts/x-camera/framing.png) and [ray checks](../tools/checks/results/2026-12-29-camera-x-rays.txt).
- Moving the X motor 35.3 mm over the Z rail frees its former location.
  The original chain base and screws stay put and seat on the carrier.
  K14 kept the printed motor block and idler shapes. X3 later removed the motor block rail stop. Sensorless homing
  remains at the idler. Allow about 70.6 mm more across the two straight
  belt runs. Measure with the actual 9 mm pulley and tensioner before cutting.
- The upright carrier failed the support-free review. The replacement prints
  on its flat motor side, with the belt opening in each layer. Two M3×8 screws
  inside the back fasten it directly to the inclined pad. The two extra nuts
  would need access through the bed face or the cable bend, so these two holes
  take heat sets. Thin M3 square nuts remain at the ends and chain base.
  The [earlier combined slice](../tools/checks/results/2026-12-29-camera-x-slice.txt)
  has no supports. The end washers give the M3×8 screws 1.1 mm tip clearance.
- Trial barrel projection is 5 mm. Verify the board, cable loop under the
  motor, chain entry, tie access, beam nuts, focus and motion. Physical validation remains
  open in [#54](https://github.com/farhoodlabs/printer-kevin/issues/54).

- The [carrier-only plate](../parts/x-camera/kevin-x-camera-mount-A1-mini.3mf) separates
  the chain joint fit from the unverified camera module. The 30% gyroid trial had
  marginal starts at layers 31 and 87. The [40% gyroid slice at 0°](../tools/checks/results/2026-12-30-camera-stuart.txt)
  gives both ends of each bridge run contact with preceding material.
- **December 30, housing.** The owner confirmed the earlier riser housing closed with
  the cable attached. Its 9.2 mm recess seats the board 6 mm behind the front face.
  A 9 mm board could move between the previous X-beam rails until it hit the screw
  heads. The new back supports it on plastic and recesses those heads by 2.4 mm.
  The cover restores 4.1 mm beyond the nominal PCB end. Both halves clear a trial
  wire turn while retaining the square nut. The [two-part slice](../tools/checks/results/2026-12-30-camera-housing-stuart.txt)
  replaces the three-object plate. Check the actual lead and board retention on the bench.

## Power supply mount

**Current trial, 2026-12-28, print hold.** See [parts and assembly](../parts/psu-mount/).
These entries follow the design history. P20–P23 cover the current joints, 50 mm span
and removable IEC panel. P15–P19 record the earlier spacing and covers.

**P15. Reinforce both arms and align the visible endcaps.**
- The owner questioned the arms' stiffness and asked for the PSU to start level with the Y endcap.
  Each bracket now has a 4 × 4 mm diagonal in its first 4 mm of print height. The middle rib has
  3 mm fillets. The brace fits below the 15 mm sensor lane. This supersedes P4. Stiffness in
  printed PETG remains unmeasured.
- The cap aligns at Z 0 and 66.5 with the idler. The supply sits inside it at Z 2.1–64.1, 47 mm out
  from the extrusion. Moving it forward to Y 91 restores its earlier fore-aft position. The frame screw
  axes stay at Z 15 and 45. The outer plates have four end-fed M3 nut pockets.

**P16. One-piece removable cap and recessed mark.**
- The owner wanted the adjacent idler's chamfers and side access like the rear. The trial cap was modelled
  with two M3×18 screws from the front. The owner chose the removable nose to eliminate
  the door's 1.27 mm corner (#60). On 2026-12-28 the cap moved to a continuous
  3.8 mm side, a 45° inner ramp and the same 7 mm exterior bevel. Pull the nose forward
  25 mm for terminal access. The separate front panel and its four M3×10 screws are retired.
- The rear panel stays plain yellow to match the cap. The owner specified the Farhood Labs F-side mark in place of the earlier gears.
  It is cut 0.8 mm into the 3.2 mm front wall to keep the face flat on the bed, all one colour.
  The original optional SVG build was retired in P23.
- The [rear fit check](../tools/checks/results/2026-12-27-psu-back-cover.txt) now includes the IEC
  support and the independent plain rear panel. The stock cover has a 0.4 mm web across each screw
  passage. Its back edge is 16.4 mm ahead of the cage's rear end. This updates P9.

**P17. Camera variant retired, 2026-12-28.**
- The owner selected the OV5640 on the Z riser. The earlier C920 tilt claim was withdrawn
  in [#33](https://github.com/farhoodlabs/printer-kevin/issues/33). The camera arm, adapter
  and alternate cap have been removed from the build. Deleting the four suppressed camera
  features in SolidCraft left the public cap STL byte-identical. The recessed version had no
  camera features. Fastening remains open under P19.

**P18. Replace the four end-fed hex pockets on the reinforced brackets.**
- [#51](https://github.com/farhoodlabs/printer-kevin/issues/51) found 0.128 mm³ of interference
  at each upper nut. The old pointed stops also obstruct a square nut. Flat stops and flared
  entries now accept 5.5 × 5.5 × 1.8 mm M3 DIN 562 nuts at the original four axes. The covers
  stay unchanged. Each M3×8 screw passes through the 2 mm flange and 2 mm bearing wall.
- The [assembly checks](../tools/checks/results/2026-12-27-psu-nuts.txt) give a 0.25 mm gap at
  every centred nut. The [sample](../parts/psu-mount/#square-nut-sample) isolates the upper front
  slot for physical validation. Loose nuts can slide out. Verify fit, clamping, access with actual
  wiring, cover removal and creep before release.

**P19. Hold the cap and front arm for joint review, 2026-12-28.**
- Both arms are printed. The recessed cap print started. The recommendation was withdrawn because
  the screw paths were checked without demonstrating retention or repeated removal. The owner
  wants the joint considered as a whole. Both parts and screw locations may change.
  [Measurements and open questions](../parts/psu-mount/#cap-fastening-hold).

**P20. Match both ends of the supply, 2026-12-28.**

P21 and P22 supersede the original spacing, rear shell and IEC support below.

- Each cap now takes two M3×16 screws into thin M3 DIN 562 nuts at the side of the arm.
  Tabs cover the nut entries when the shell seats. The four M3×8 flange screws remain independent.
  Both printed arms predate this change. Both replacements would be reprints. The new joint
  needs a bench check for nut fit, head seating and repeated service under #57.
- The owner requested a one-piece rear shell about 20 mm shorter with the personal mark on
  the former door side. The new shell leaves 50.6 mm from supply end to IEC mounting face.
  This iteration used Aldoale's original IEC support unchanged. Inlet body, boots, service slack, lead bends and insert fit remain open under #56.
- The [heat sink proposal](frame-geometry.md#heat-sink-trial) is separate. The arm spacing stays
  at 47 mm pending selection and measurement of the sink and tape. Cooling remains open under #23.

**P21. Reserve 50 mm between the PSU and the 3060, 2026-12-28.**
- The owner selected the spacing while looking for a suitable heat sink. This supersedes
  P20's 47 mm placement. The two arms gain 3 mm at their frame seats. The upper seat is
  relieved and bevelled for the belt. The lower one is counterbored. Each M5 grip remains
  6 mm. The two cap STLs are unchanged. No heat sink is included in the print set.
- The owner sets the wire length and specified 53 mm for inlet and leads combined. The
  [flange seat](../parts/psu-mount/#short-rear-housing) gives 55 mm from the reference
  inlet face. Check the actual clip fit, lead bends and insulation independently.

**P22. Keep the inlet serviceable, 2026-12-28.**
- The original ring no longer determines the rear shape. The owner wants the inlet removable
  without reaching down the deep shell. The [flush panel](../parts/psu-mount/#short-rear-housing)
  uses two diagonal M3 buttons and a 1 mm clip seat. The owner started the front cap on Gru (P1S).
- A full-height return closes the 12.6 mm opening at the PSU end. Any subsequent arm revision
  should preserve the actual front cap joint. The old arm shape is open to redesign.
- [Bambu Studio](../tools/checks/results/2026-12-28-psu-bambu.txt) used normal automatic
  supports from the build plate under the rear shell's panel seat. The separate panel lies
  face down without support. The [IEC check](../tools/checks/results/2026-12-28-iec-seat.txt)
  covers this panel. The owner reported the rear shell printing on Gru and the replacement
  arms on Stuart. See [print history](../parts/README.md#psu-print-history) for each revision.

**P23. Put the IEC seat on the bed and correct the M5 clearance, 2026-12-28.**
- The owner abandoned the rear shell on Gru after the shelf printed over air. The
  [section](../parts/psu-mount/rear-seat-section.png) shows the 7.6 mm overhang. Removing
  the recessed seat and moving both cheeks puts the new shell directly on the bed.
  That revision put the 3.6 mm panel outside. P24 supersedes this rear joint.
- The owner requested the Farhood Labs F on both public caps. The marks are in
  the two SolidCraft designs. The front solid matches the earlier recessed export.
- The earlier M5 label update left Ø6.4 mm bores. The four cut features now share
  `FrameBore` at 5.5 mm. The owner is keeping the existing 50 mm arms. Grip and
  cap fasteners are unchanged. See [evidence](../tools/checks/results/2026-12-28-flat-seat-fit.txt).

**P24. Make the whole rear face removable, 2026-12-28.**
- The owner cancelled the raised-bezel revision. Both rear prints changed. The 71 mm shell
  starts on its flat seat and the 4 mm face carries all four bevels. The joint sits on a 1 mm land behind the main bevels.
  A 0.4 mm break on each side relieves the mating edges. Two unequal 2 mm locating lips
  key the face. The owner proposed a captured lip in a groove with two supported ends.
  Both Bambu Studio profiles bridge the 2.3 mm width. [G-code check](../tools/checks/results/2026-12-28-full-face-bambu.txt) The inlet moved 2.3 mm towards the frame to centre it. The 55 mm allowance remains.
- Two recessed buttons on 41 mm centres replace the diagonal pattern. The IEC face covers
  the cap screws. Remove the face first. [Installed view and checks](../parts/psu-mount/#short-rear-housing)
- Before any print recommendation show the owner every finished part in the full assembly
  and verify the actual print geometry. Repeat on revision. [Review steps](../AGENTS.md)

**P25. Load two thin M3 square nuts behind the keyed IEC face, 2026-12-29.**
- P24 carried over two heat-set bores without checking the preferred nut path. The
  71 mm shell now takes two 5.5 × 5.5 × 1.8 mm DIN 562 nuts through the flat face.
  They slide down to stops behind 2.6 mm of plastic. The slots are closed toward
  the inlet and terminal cavity. The keyed plate covers both entries.
- The M3×8 buttons, 41 mm spacing, panel, mounting screws and 55 mm depth stay
  unchanged. [Checks](../parts/psu-mount/#short-rear-housing) cover nut insertion,
  anti-rotation, screw clearance, the assembled joint and support-free toolpaths.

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
- Evidence: [`psu-back-cover`](../tools/checks/results/2026-12-26-psu-back-cover.txt). His IEC support was read later the same day (PR #46): a plate
  4.9 mm thick on the cover's rear end, 70.6 mm behind the supply's mains terminals. It shares no volume with
  the cover, the door, the bracket, the supply or the Y motor.

**P10. The supply is held by nuts in the plates, not by threads in the supply** (2026-12-26, issue #24)
- The audit found that the supply's mountings are open 3.3 mm slots; the README had the screws going into
  threads. Confirmed on Mean Well's drawing, which also gives 3 mm from each end where the script had 3.2.
- Decided: a hex nut slides into a slot in the end of each plate; an M3×8 goes in from the supply's cover side,
  as Mean Well mean it to. Hex nuts are the owner's first choice of fastener, and nothing has to be reached
  between the plates. The slot's mouth is flared, after C7.
- Rejected: his M3×16 with self-locking nuts. The nut is too tall for a 5 mm plate, and the screw reaches into
  the accelerometer's lane.
- **Assumed:** 2 mm of base under the screw head; room for the head in the supply's corner.

**P11. A chamber in the cap's hidden face for the DC leads** (2026-12-26, issue #25)
- The audit found that the solid cap left 0.3 mm in front of the supply's end, where its DC leads come out.
  P3 moved the supply back and never asked where its leads went.
- Decided: a chamber in the rear face, 28 mm deep, open below. The leads turn down in it and leave under the
  cap toward the front case. The owner's "exact same shape" holds from the front, the top and both sides.
- Rejected: moving the supply further back (it has already gone 11.3 mm), and an opening in a visible face.
- **Assumed:** the terminals' places, scaled from the drawing; leads no thicker than 4.5 mm.

**P12. The cap cut down on its outer side, and its chamber given a roof** (2026-12-26, PR #46, **model only**)
- Asked: "why is the block in front of that uhp350 so chonky? it doesnt' have to be that wide if on reason for it
  to be".
- Why it was: P3 made the cap the idler's whole shape at the owner's word ("even if it is bigger than it needs to
  be"). That shape is 57.2 mm wide and reached 16.4 mm beyond the supply's outer face. With the camera arm gone
  (K9) nothing used that part: it was their thick cheek, its notch and its chamfers.
- Done: the cap ends flat 4 mm beyond the chamber for the leads, 4.5 mm beyond the supply. 45.3 mm wide, 84 cm³
  (was 113). The cut goes through the span of their cheek that has one section from end to end (X -115.4 to
  -102.2), so the flat face is that section; its edges are taken off by 1.5 mm. The side towards the idler, the
  height, the depth and the front face's level are the idler's, as before.
- What sets the width now: the seat on the front bracket's end and the 15 mm lane (9.8 mm), the supply (31 mm),
  the chamber's outer wall and 0.5 mm of air (4.5 mm).
- **Found while measuring, and fixed:** P11's chamber was open at the top. Their thick cheek is 48.5 to 57 mm
  tall at the rear and the chamber is 56; over X -108.5 to -102.2, Y 80 to 97.5 there was no cap above the leads
  (88 mm² seen from above), while P11 and the README said the top was untouched. The cheek that is left is filled
  to 60 mm, level with the block beside it.
- Rejected: taking out only the 6.9 mm that keeps the outer notch (50.3 mm wide, 9.5 mm beyond the supply): the
  notch would then be the only reason for 5 mm of width. Rejected: a thinner outer wall by narrowing the chamber:
  where the terminals are across the supply's thickness is not measured.
- Evidence: [`psu-mount`](../tools/checks/results/2026-12-26-psu-mount.txt): no hole in the front face; the
  chamber shut on its outer side, roof, front and the bracket's side (all 0.000); every earlier line unchanged.
  [`carriage-sweep`](../tools/checks/results/2026-12-26-carriage-sweep.txt): only the arm's row is gone.

**P13. Aldoale's front cover, unchanged, in place of the cap; the supply back where it is** (2026-12-26, PR #47, **model only**)
- The owner: "you didn't use any of the front (dc) part of aldoales mount why? it would be better to combine from
  what im' seeing. also the outside contour on that front block for the uhp350 is lazy bullshit now".
- Why it had not been used: P3 took "match the Y idler" as the whole brief for the front, and his parts are CC BY-ND,
  which I read as "leave them alone" when it only forbids passing on a changed copy. His front cover was never put
  on the new bracket to see. P9 did exactly that for his back cover, and it fitted.
- Tried now: his front cover clashed with the front bracket only at the two tongues that keyed the cap (226 mm³).
  Without them it shares no volume with the bracket, the supply, the idler, the extrusion or the belt.
- Done: the cap (P3 to P7, P11, P12) is removed. The front bracket's plate ends level with the supply's front end
  and has his two 2.8 mm holes in that end, as the rear plate has; tongues, the two long cap screws and the
  thickening they ran through are gone. His front cover, back cover, IEC support and side door go on unchanged.
- **Also undone:** P3 had moved the supply 11.3 mm back along the extrusion to make room for the cap. It is back
  where his supports hold it. The brackets are now his supports' places and plate lengths (front 36 mm, rear 25),
  moved 15 mm out and 15 mm up, with the nut slots of P10.
- What his cover does that the cap did not: covers the DC terminal screws; shuts the leads' space on five sides with
  one way out; 24 cm³ against 84; the same section as his back cover.
- On the contour: P12's flat outer side took width off without giving the side a shape. It is not reshaped; the
  block it belonged to has no job left.
- Rejected: his front cover with an idler-shaped piece in front of it, to bring the front level with the idler's
  (15.8 mm). It would be there for looks only, which is what the owner objected to in the cap's width. Not drawn;
  the owner has not been asked.
- Evidence: [`psu-front-cover`](../tools/checks/results/2026-12-26-psu-front-cover.txt), 0 faults;
  [`psu-back-cover`](../tools/checks/results/2026-12-26-psu-back-cover.txt) and
  [`psu-mount`](../tools/checks/results/2026-12-26-psu-mount.txt) rerun at the new positions;
  [`carriage-sweep`](../tools/checks/results/2026-12-26-carriage-sweep.txt) without the cap's row.
- **Not known:** how the two long screws of his front cover are reached; whether kevin's leads pass his opening
  (four 4.5 mm leads do; it is about 9.7 mm tall at its narrowest).

**P14. Mean Well's own model in place of the box** (2026-12-26, PR #48, **model only**)
- The owner: "why no actual uhp350 model?" Because none had been fetched: the supply in every check was a box of its
  outside sizes, and Printables has mounts for it but no model of it. The owner gave the go to fetch Mean Well's
  (`UHP-350(201111).stp`, from their UHP-350(R) page). Since R5 it is stored inside `cad/kevin-printer.sc`.
- Placed with its base on the plates and its DC end forward, which fixes the way up. P10's assumptions hold: the
  base is 2.0 mm thick; the mountings are open notches (4.3 wide, 4.6 deep from the end, 46.4 apart, 7.8 from each
  edge), and an M3 on each bracket's line passes through its notch.
- It shares no volume with the brackets or with Aldoale's four covers. His front and back covers each stop against
  their end of the supply and touch it nowhere else.
- New from it: the DC terminal block is against the base's side, 2.0 to 12.5 mm from its outer face, across 56 of
  the 62 mm; the supply's own cover ends 12.5 mm short of each end.
- One body of its 19 stands 0.3 mm proud of the base's outer face, between the brackets. Tested: it shares no
  volume with either bracket.
- Evidence: [`psu-real-supply`](../tools/checks/results/2026-12-26-psu-real-supply.txt). 0 faults.
- **Not known:** how well kevin's own supply matches their model.

## X axis

**X1. The 9 mm X motor cage gets the chain base's mount** (2026-12-26, **model only**)
- The owner, looking at the whole printer drawn with their parts: "doesn't have the 9mm X belt mod either", then
  "the 9mm motor block for X needs modification for the mount for the cable chain".
- The mod is Dan Cernogorsky's (Printables 297798, CC BY-NC-SA 4.0). kevin's drag chains are Squirrelbrain's;
  their base bolts to the top rear of **his** motor cage with two M3×16 into square nuts. Dan's cage is solid
  there.
- Decided: Dan's cage, unchanged but for two 3.4 mm holes, two square-nut slots open at the rear face, and a
  0.5 mm pad that makes the deck level under the base. Each is where and what it is on Squirrelbrain's cage,
  read from his model, so his base and its own screws and nuts fit as they are.
- Rejected: hex nuts, the owner's first choice of fastener elsewhere. The base and its hardware are his and are
  already on the machine; a square nut also cannot turn in a plain slot.
- Not copied: the horn of his cage that carries the X endstop plate. kevin homes X without a switch.
- Evidence: [`x-motor-cage`](../tools/checks/results/2026-12-26-x-motor-cage.txt), run with his chain base
  exported from his machine model: 0 mm³ shared, both nuts held.
- **Not known:** how Dan's cage itself fits kevin's gantry and motor; which of his two idlers kevin needs.

**X2. Verify both X ends on the installed beam** (2026-12-29, **print hold**)

- [#76](https://github.com/farhoodlabs/printer-kevin/issues/76) The chain joint in X1 passed in isolation.
  The previous assembly located the cage from that joint and put it 3 mm too far forward.
  The [revised block](../parts/x-motor-cage-9mm/) seats on the beam with the motor
  moved back 3 mm. The chain screws stay fixed, 7.636 mm from the new rear face.
  K14 moves this block over Z. The camera carrier now takes the two thin
  square nuts and the unchanged chain base.
- [#77](https://github.com/farhoodlabs/printer-kevin/issues/77) The owner measured 12.8 mm across the bearing.
  Trial the [14 mm pocket](../parts/x-idler-9mm/) with equal 0.5 mm shims and a longer
  axle. The original throat left 0.097 mm clearance. The 18.8 mm throat and R9.4 seat
  now clear the measured Ø17.8 mm flange by at least 0.496 mm during insertion.
  Keep the original housing on hold. The original 6 mm pulley remains at the motor.
- [Installed clearance and slicer evidence](../tools/checks/results/2026-12-29-x-drive.txt)
  and [print file comparisons](../tools/checks/results/2026-12-29-x-drive-assembly.txt).

**X3. Remove the rail stop from the shifted motor block** (2026-12-30)
- K14 moved the motor beyond the end of the MGN12 rail. A clearance test still passed
  with the old stop present. The intermediate three-screw version removed
  the 6 mm projection and the 8 mm return to the M5 boss. The shoulder follows the
  existing 45° bevel. The idler, sensorless home and chain attachment remain unchanged.
- The [X3 check](../tools/checks/results/2026-12-30-x-no-stop.txt) tested the
  maximum deck height and the empty space under the old lip. The original block fails both.
  The replacement pulley and hardware fit remain open in [#76](https://github.com/farhoodlabs/printer-kevin/issues/76).

**X4. Restore the upper wall and fourth beam screw** (2026-12-30, supersedes X3)
- Removing the stop still left a cutout for a rail that ends inboard of the motor.
  The [four-screw block](../parts/x-motor-cage-9mm/) carries the full 11 mm wall to the beam
  and continues the motor screw passage. The added M5×10 sits 1.5 mm closer to the middle
  than its lower counterpart. Mirroring the lower hole would leave only 0.495 mm between
  passages. The offset leaves 1.995 mm and 3.5 mm between the two upper slot nuts.
- The three existing slot nuts sat 0.10 mm inside the extrusion lips in CAD. All four now
  seat on the lips. The [drive check](../tools/checks/results/2026-12-30-x-4xM5.txt)
  checks for material in the former recess, four seated fasteners, slot entry and key access.
  The X3 and X4 outside dimensions are identical. Use the two upper seats to distinguish them.

**X5. Remove the obsolete chain mount from the motor block** (2026-12-30, supersedes X4)
- The XZ joint moved to the camera carrier, but X4 left two chain screw holes,
  two nut slots and two raised seats on the motor. All six features were deleted
  from the SolidCraft timeline. The opening between the seats belongs to the
  upstream cage and stays. The four M5 mounts and motor position stay as in X4.
- The old check still required both unused nuts to fit. The [replacement check](../tools/checks/results/2026-12-30-x-clean.txt)
  compares both locations to the unmodified cage through the entire depth of the
  old pockets. It rejects the X4 mesh even though both revisions have the same
  outer dimensions and four mounting screws.

## Mistakes made and corrected

Listed together because an audit should find them easily.

| What | Corrected in |
|---|---|
| The bed's most forward position was 14.8 mm short in every check and in the frame notes: the carriage block was stopped at the idler's bounding box, not its shape. The nozzle's line was then worked back from that (R4) | #40 for the checks and the claims; #41 for the camera arms that relied on it (K5) |
| The carriage plate was taken as a rectangle out to 25 mm; it is a point reaching 28 mm (R4) | #40 |
| The front lid was only ever lifted against my own parts: two of the frame's bolt heads held it down (C9) | #39 |
| The front bottom was never tested for going on, and as drawn it could not (C10) | #39 |
| Rear case: the lid-screw block closed the inner ends of two of the baffle's insert holes (C11) | #39 |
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
| The printed rear bottom's board nut slots started 0.5 mm above the floor | #36 |
| README had the supply's screws going into threads; it has open slots | #37 |
| No way out for the supply's DC leads behind the solid cap | #37 |
| The chamber cut for those leads was open at the top over 6.3 × 17.5 mm, where the idler's cheek is lower than the chamber; P11 and the README said the top was untouched (P12) | #46 |
| A front cap was drawn, moved, hollowed and narrowed over six entries without Aldoale's own front cover ever being tried on the new bracket. It fits unchanged (P13) | #47 |
| The first riser camera mount stood 24 to 30 mm out where a spool's flange hangs 21.2 mm out: the spool holder's file had not been read (K8) | #45 |
| A test-open of the 90 MB design was started in the owner's SolidCraft without warning and ran on all its cores for about a quarter of an hour (R5). The check for the file reads it as a zip instead | #49 |
| "Parts of unknown licence stay out; a CC BY-ND part may not be passed on changed" stood among the owner's standing instructions, and the README said no third-party file is in this repository. Both were mine. The SolidCraft design was kept out for a day on the strength of them, and a copy with two parts swapped out was begun unasked (R5) | #49 |

## Open and unverified

The [case print history](../parts/README.md#case-print-history) records both bottoms and both lids,
including the earlier rear bevel. The [PSU history](../parts/README.md#psu-print-history) records
the earlier pair started on Stuart and the superseded rear shell attempts. The owner
confirmed both arms, the recessed front cap and the keyed rear shell printed
on 2026-12-29 and confirmed the printed IEC face fits the keyed shell. The owner
reports M6-sized holes on the arms. The printed revision remains unidentified.

**Physical fit remains unverified** for both revised bases, the front and rear lids, the screen's plate, the X beam camera
mount, the 9 mm X motor cage, both supply brackets, both cap-to-arm joints, the IEC inlet and hardware,
the FBS backplate and the two cable covers.

**Not known about kevin:**
- Where kevin's Y range really sits on the rail. R4 takes it to be the whole rail, which fits to 0.3 mm in the
  model; every moving clearance moves with it.
- Where the accelerometer sits on the carriage and how far down it hangs (P4).
- Where the supply's front end is now, and what stands behind its rear end (P1, P3).
- The supply's base thickness, the room for a screw head in its corners, which way up it hangs, where its DC
  terminals are to the millimetre, and the size of kevin's leads (P10, P11).
- The height of kevin's feet (the models use Squirrelbrain's 16.5 mm).
- How tall the jumper plugs on the Pi's header are, and how the screen's ribbon folds (S5).
- What went wrong assembling the printed rear case bottom (C6).
- Whether the Y endstop switch is still on kevin: in the model it stands over the rear lid's corner (C11).
- Whether the current front base can be installed with the Y idler in place (#67).
- Which of the two fan clip prints was on the drivers for the 1.7 A test (E6).
- The spool holder height, LED strip projection and actual OV5640 lens and cable dimensions (K14).

**Not decided by the owner:**
- The look of the screen set into the case (S5).
- Which repository is the home of the notes (R1).

**Known weaknesses left as they are:**
- The Pi's SD card cannot be slid out in the front case: the Pi comes off its four screws to change it (front
  case README).
- The cap fasteners are under review (P20–P22, #57). Repeated removal is untested.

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
| #36 | Rear case: nut slots redrawn after the first print | C7 |
| #37 | Supply held by nuts in the plates; a chamber in the cap for the DC leads | P10, P11 |
| #38 | Front case: the same nut slots | C8 |
| #39 | Cases on the frame: front lid notch, front bottom's way on, rear baffle insert holes | C9, C10, C11 |
| #40 | One model of the bed's travel; its forward limit corrected; the clearances that changed | R4, K4 |
| #41 | Both camera arms: pivot 15 mm further forward | K5 |
| #42 | X motor cage for the 9 mm belt, with the chain base's mount | X1 |
| #43 | The camera arm on the idler removed | K6 |
| #44 | Camera mount on the Z riser for an OV5640 in Biny's housing | K7 |
| #45 | The riser camera mount redrawn to stand behind a spool on DJ_Designs' holder | K8 |
| #46 | Camera arm off the supply's cap; the cap narrowed and its chamber roofed | K9, P12 |
| #47 | The cap removed: Aldoale's front cover goes on the front bracket unchanged; the supply back where it is | P13 |
| #48 | The brackets and Aldoale's covers tested against Mean Well's own model of the supply | P14 |
| #49 | The SolidCraft design of the whole machine in `cad/`, with its export recipe; a rule that was never the owner's taken out | R5 |
| #50 | The outcome of the design file's test-open | R5 |
| #68 | Cases, driver cooling, Y carrier, print register and OV5640 selection | Cases, F3, P17 |
| #69 | Matching cap fasteners and shorter rear housing | P20 |
| #70 | 50 mm span, closed return and removable inlet panel | P21, P22 |
| #71, #72 | Y belt check and M5 frame screw correction | [Frame geometry](frame-geometry.md#y-belt-beside-the-psu) |
| #73, #74 | Arm reprints and recessed rear cap started | [PSU print history](../parts/README.md#psu-print-history) |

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
