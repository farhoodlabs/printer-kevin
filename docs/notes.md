# Running notes

> [!CAUTION]
> **Print hold except for the [seven first-fit plates](../parts/README.md).** Treat every design and variant as suspect.
> Extensive printability and hands-on assembly validation are outstanding. This overrides all
> earlier print advice, CAD checks, slicer results and reports of a part being fitted.
> [Individual holds and required tests](../parts/README.md)

The working log for kevin, oldest decisions first within each section. It was kept as `docs/kevin.md` in
[farhoodliquor/printers](https://git.farh.net/farhoodliquor/printers) and copied here on 2026-12-25. Where an entry
and the README disagree, the README is the newer. "printer-configs #NN" means a pull request in
[farhoodliquor/printer-configs](https://git.farh.net/farhoodliquor/printer-configs). File names such as
`printer-kevin.cfg` are in that repository; `parts/kevin/...` paths are in `printers`.

## 2026-12-30

- The owner reported the [71 mm rear PSU shell with M3 square nuts](../parts/psu-mount/#short-rear-housing)
  printing, then cancelled the job to prioritize the X block. The 4 mm IEC face fitted the previous shell.
- Moving the motor over Z put it beyond the rail. Removing the stop alone still left
  the rail recess. The [four-screw block](../parts/x-motor-cage-9mm/) fills that recess and adds an upper M5×10.
  The previous three-screw file without the stop is the same size. Identify this one by the two upper seats.
  The final `4xM5-clean` revision also removes both M3 bores, nut pockets and raised seats.
  The XZ carrier alone takes the chain. Replacement print and fit are unconfirmed.
- [Stuart’s carrier-only plate](../parts/x-camera/kevin-x-camera-mount-A1-mini.3mf) is for a first fit of
  the XZ chain joint and the two beam screws. Load the carrier nuts before the motor block nuts.
  Camera electronics, inserts and both shells remain outside this fit check.
- The previous OV5640 housing fit with the cable connected. The separate [two-piece
  housing plate](../parts/x-camera/kevin-ov5640-housing-A1-mini.3mf) restores its
  9.2 mm board recess, 6 mm seat depth and 4.1 mm connector space past the board.
  This back uses recessed carrier screws. The lead turns through a relief in both halves.
  The owner started the two shells on Stuart on December 30. Print result and fit are pending. [Bench fit and installed views](../parts/x-camera/#housing-fit).

## 2026-12-29

- **[Y chain](../parts/y-chain/).** The existing frame foot fits and works. The owner counted 12 links.
  The updated assembly reaches both Y limits in the [travel check](../tools/checks/results/2026-12-29-cad-y-chain.txt).
  The earlier rear reach warning applied to the ten-link STEP.

- **2026-12-29 · Printed on Gru (P1S).** The owner confirmed the X motor block and idler both came out well. Hardware fit and belt tracking are still open. The exact P1S plate was not recorded.
  The owner measured 12.8 mm across the bearing.
  The [14 mm housing](../parts/x-idler-9mm/) leaves 0.2 mm total with two 0.5 mm shims.
  The revised 18.8 mm opening clears the measured Ø17.8 mm flange by 0.496 mm in CAD. Confirm shim contact and the M5×30 trial with a 1 mm head washer.
  The [motor block](../parts/x-motor-cage-9mm/) was 3 mm forward. The correction seats
  it on the beam, brings the motor back with it and keeps the chain screws fixed.
  The belt clears by 1.65 mm. [Earlier block and Bambu Studio review](../tools/checks/results/2026-12-29-x-drive.txt)
- The owner reports an M5 head almost passes through the printed PSU arms. The
  [frame pad and tool opening](../parts/psu-mount/) have different diameters.
  The physical pair needs identification before considering a reprint.
- The [OV5640](../parts/x-camera/) follows the X beam in Z. The X motor now sits 35.3 mm farther
  toward the column. The two straight belt runs gain about 70.6 mm in total.
  The new carrier takes the chain base in its original position. The lens is 8 mm
  above the nozzle and points 12° down and 21° forward. The carrier and
  both shells are unprinted. The new carrier prints flat on its motor side without supports.
  The lens in CAD is a trial gauge. Verify the actual
  barrel, field, wire path and focus before committing to this layout.
- Kevin's accent filament is Inland Yellow PETG. The owner describes it as more orange than
  Bob's lemon yellow. The SolidCraft preview uses `#FFB51B` as an estimate.
- Replaced both rear IEC heat-set bores with face-loaded M3 DIN 562 pockets.
  The [new shell](../parts/psu-mount/#short-rear-housing) keeps the same keyed panel.
  The five-wall P1S slice turned across open air on layer 26. Use the reviewed two-wall plate for a fit check only.
- The owner confirmed the recessed front PSU cap and earlier insert version of the keyed 71 mm rear shell are printed.
  The owner also confirmed the printed 4 mm IEC face fits the keyed rear shell.
  Inlet retention, fastening and removal with leads attached remain unverified.
- The owner reported successful prints of both [50 mm PSU arms](../parts/README.md#psu-print-history)
  and then reported M6-sized holes. The initial log incorrectly attributed the prints
  to the Ø5.5 mm exports. The submitted plate and physical bore sizes remain unverified.

## 2026-12-28

- **[SolidCraft](../cad/).** The repo and personal printer assemblies now share the M3 Pi
  base, corrected rear lid, both fan sets, ten-link Y chain and 50 mm arms. The M5 frame
  labels changed without altering the bores or print files. Both caps subsequently gained the recessed marks in the standard build. The [assembly audit](../tools/checks/results/2026-12-28-cad-sync.txt)
  checks the saved links and 15 installed parts. Physical fit remains open.

- **Y belt.** The owner reports the lower belt 50 mm above the bottom of the 3060.
  The owner confirms clearance for the M5 arm screws and the separate rear motor mount M6.
  [The earlier conflict](frame-geometry.md#y-belt-beside-the-psu) came from a hardware assumption.
  The front cap interface stays unchanged.

- **UHP update.** Gru's 75 mm rear shell failed at the unsupported seat and was scrapped.
  The owner cancelled the next revision with the proud bezel. The [new pair](../parts/psu-mount/#short-rear-housing)
  uses two locating lips in closed grooves behind the perimeter bevels. The owner reported the
  71 mm shell printing and identified both locating grooves. See December 29 for the fit check.
  Every print recommendation now requires showing the owner the finished part on Kevin and
  checking the print mesh against the installed part. The front cap is unchanged.
  The frame bores on both 50 mm arms changed from Ø6.4 to Ø5.5 mm.
  The two recessed Farhood Labs marks are standard. See [P23 and P24](decisions.md#power-supply-mount).

- **Camera.** The owner retired the C920. The [fixed X camera](../parts/x-camera/)
  is the current design. The PSU carries no camera hardware. Earlier camera options are historical.

- **[Case print history](../parts/README.md#case-print-history).** The owner has all four case
  pieces. The rear lid is the earlier one with marks at the filled vents. The corrected
  revision remains unprinted. Physical assembly checks remain open.
- **[Power supply](../parts/README.md#psu-print-history).** Both earlier arms are printed.
  A stop was advised on the earlier front cap. Its outcome is unknown. The [cap joints](../parts/psu-mount/#cap-fastening-hold)
  use two M3×16 screws each and side-loaded square nuts. The rear cap is 20 mm shorter.
  Fit of the joint, inlet and harness remains open. The owner requested **50 mm** clear from the PSU to the 3060.
  The revised arms move the PSU and caps out 3 mm and preserve the 6 mm frame grip. The reference inlet
  face is 55 mm from the supply end, leaving 2 mm beyond the owner's 53 mm wired allowance.
- **Frame check.** The printed front lid lacks the December 26 clearance at the corner plate (#28).
  The printed base also clashes with the idler on the earlier installation path (#67).
  [Full test](../tools/checks/results/2026-12-28-case-on-frame.txt).

## 2026-12-27

- **SKR 2 base trial.** The [four wider posts](../parts/rear-case/#skr-2-post-sample) have raised
  washers, flush entries and flat stops for thin M3 square nuts. A two-layer bridge replaced a
  circular perimeter that started over the empty slot. The one-post sample still needs a physical
  fit test. A subsequent [rear-base revision](../parts/rear-case/#lid-nut-seats-in-the-rear-bottom)
  replaces the four lid nut slots with stepped square seats. The lid stays unchanged.

- **DC routing plan.** Both cases will receive 24 V. The Pi's 24 V to 5 V buck converter will
  go inside the front case. The rear SKR 2 gets 24 V only. The converter mount is deferred.
  [#25](https://github.com/farhoodlabs/printer-kevin/issues/25) tracks the cable paths.

- **All parts on print hold.** The owner reported about ten hours of wasted printing. Both M3
  screws and nuts failed to fit the printed [front Pi mounts](https://github.com/farhoodlabs/printer-kevin/issues/53).
  The [rear case](https://github.com/farhoodlabs/printer-kevin/issues/31) had a separate nut
  insertion problem. All earlier print recommendations are withdrawn, including the
  rear lid. See the [register](../parts/README.md) for the open tests. Earlier slice and rebuild
  records predate the STL hold headers. No part has been cleared by these results.

- **Manual power.** The owner dropped the planned relay. The front base no longer has relay posts
  or mounting holes. This supersedes the historical relay layout and hardware notes below. The
  existing Moonraker configuration already omits power switching.
- **Front base, model only.** The [four Pi posts](../parts/front-case/#pi-m3-mounts) take M3×10
  screws and side-loaded DIN 562 thin square nuts for the owner's reamed board. The base exports
  from SolidCraft. The lid is unchanged. The [check](../tools/checks/pi_mounts.py) tests nominal
  hardware paths. Check the real nut slots, board clearances and access under the screen support.

- **EVA 3 FBS and 9 mm X belt, ABS, unprinted.** Kept Squirrelbrain's FBS 1.1 duct. The
  [combined backplate and two covers](../parts/eva-fbs-9mm/) mate with the 9 mm grabber.
  The assembly splits the belt at its two clamps. See [X1](decisions.md#x-carriage).
- **Rear cooling revision.** [#58](https://github.com/farhoodlabs/printer-kevin/issues/58)
  supersedes the earlier lid trial. The [new base](../parts/rear-case/) carries all four upright
  2510s, four honeycombs and the SKR 2 shifted 12 mm toward the cross piece. The yellow lid
  clears the black panel. Both flat faces stay on the bed. Cooling and hardware fit remain open.
- **4010 lid hardware.** Both [exhaust grilles](../parts/rear-case/#lid-exhaust) now carry
  recessed hex seats, with four socket screws per fan installed from inside. This supersedes
  the earlier countersunk fan hardware. The closest modeled gap at the Pi is 5.1 mm.
  [#59](https://github.com/farhoodlabs/printer-kevin/issues/59) tracks hardware and wiring checks.
- **UHP-350 mount, model only.** The [current files](../parts/psu-mount/) replace the solid-cap
  version below. Both brackets have a 4 × 4 mm diagonal below the sensor lane and filleted rib roots.
  The PSU runs from Y −129 to 91, Z 2.1 to 64.1. The hollow cap lines up with the Y idler at both ends
  of its 66.5 mm height, with 15 mm between them. Two M3×18 screws enter from the front.
  Four M3×8 screws secure the supply to thin square nuts. The [upper seat sample](../parts/psu-mount/#square-nut-sample)
  isolates the fit check for #51. Each centred nut clears its cover by 0.25 mm in CAD.
- **Access and finish.** The front cap now comes off as one unit. Moving it forward 25 mm
  opens four terminal paths. The rear panel and cap sides remain plain yellow. The public standard face has no logo. The owner's build uses
  the Farhood Labs F-side SVG recessed 0.8 mm in the single-colour bed face. The separate camera version
  was retired on December 28. See [P15–P19](decisions.md#power-supply-mount).
- **Checks.** The earlier 22-file rebuild predates the one-piece cap. The rear cover, IEC support and plain
  panel fit the model. The original cover has 0.4 mm of plastic across both screw bores.
  [Rebuild and fit results](../tools/checks/README.md#results).

## 2026-12-25

- **X and Y back at 1.7 A** (printer-configs #30). A 25 mm fan on a friction-fit clip over the X and Y heatsinks
  (`parts/skr2-driver-fan-clip/` here) is wired to FAN0 with the lid fan, so that output went from half to full
  power. Test: home, an X resonance sweep with Y holding still (the case that overheated Y at 1.7 A on
  2026-12-24), then both motors holding at full current until the idle timeout, about 13 minutes in all, reading
  both drivers' temperature flags every 2 seconds. Neither raised the 120°C warning.
- **Input shaper redone at 1.7 A and saved:** X `mzv` 86.8 Hz (1.0% left, smoothing allows about 22,200 mm/s²),
  Y `3hump_ei` 108.8 Hz (2.8%, about 7,900 mm/s²). Z unchanged.
- **Ghosting on the Y faces of a test cube** (the Faster profile, outer walls at about 107 mm/s and 5,600 mm/s²):
  slight, trailing the last letter of the embossed text. Y has a large resonance at 61 to 66 Hz. Tightening the
  Y belt and then the bed's silicone mounts moved it by about 3 Hz each and did not reduce it. The bed
  accelerometer is on the carriage, the rigid side of the silicone mounts, so it does not see the bed moving on
  them. Left as it is.
- **Front and rear cases drawn** (`parts/front-case/`, `parts/rear-case/` here), unprinted.
- **Front case, later the same day** (the owner): Squirrelbrain's Pi mount dropped, since all the Pi's cabling is
  internal and no port has to reach an outside face. The Pi now stands right side up on four fixed posts, the
  front wall is plain, the lid has the rear case's row of fifteen slots, the floor is solid, and the corner by the
  Y idler has his bevel and facets. Both cases: a lid post's foot stood about 1 mm out through the chamfer under
  the baffle end; trimmed.
- **Rear case, later still** (the owner): three 25 mm fans inside the lid, behind the vent slots, aimed at the
  driver row, each drawing outside air through five of the slots. They replace the heatsink clip. The model's
  heatsink height was corrected from 20 to 23.6 mm above the board.
- **Rear lid wiring** (the owner): the three 25 mm fans and the 40 mm fan all go to the electronics fan output
  together. Five tie-down bridges under the lid hold that one harness.
- **Screen on the front case** (the owner: the cases had no place for it). The screen's mount clamps to the bed
  extrusion in the corner the front case fills, so `parts/screen-mount/` hangs it on the case's front wall instead,
  at the same 45°: a bracket on three M3 screws and a back plate, with the existing front frame. The DSI ribbon
  leaves through a notch in the lid's front wall. Unprinted.
- **Wire openings** (the owner): the half-moons in both lids and the cutout by the Z riser are a quarter larger,
  and the rear lid has a notch at the rear wall's corner by the bed extrusion for the Y motor's wire.
- **Fasteners looked at again** (the owner). Two faults found and fixed in the drawings: every nut pocket was
  turned 30° from the way a nut slides in, which stopped it 0.3 mm short of its hole; and three nut slots opened
  where nothing could be pushed in (one relay post, two SKR 2 posts). The READMEs of the two cases list the rest.
- **Screen bracket redrawn round the load** (the owner: the first one was "definitely not designed around the
  load"). It hung a screen that stands 68 mm out on a 14 mm bar with one row of three screws. Now four ribs fill the
  wedge between the case and the plate, and the seat runs down the case's sloped foot and under its floor, with
  three more screws through the floor. The front case gets a fourth frame screw, in the bed extrusion's upper slot.
- **Power into the front case.** An oval hole through the floor at the front corner by the bed
  extrusion, with a tie-down behind it. The two-voltage feed plan was superseded on 2026-12-27.
- **Lid screw posts made solid** (the owner: "posts for screws sticking off in to neverland with almost no meat and
  a nut insert slot"). In both cases the slim round posts are now 13 mm blocks on the walls, or a column from the
  floor where the bottom half's wall stops at the seam; relay and board posts are 10 mm square.
- **Screen on an arm on the frame** (the owner: the bracket on the case was "nowhere near as elegant as that arm i
  showed you"). The arm they pointed to bolts where the front case sits, so this one uses the Y idler's own two M6
  bolts, 30 mm apart: a 5.8 mm side plate between the idler and the case, two rails behind the plate. Both brackets
  that hung the screen on the case are dropped, with their screws in the case. The case steps in 11.3 mm beside the
  idler for the arm's root and the power entry moved 10 mm back. Unprinted.
- **Front case started over round the screen** (the owner rejected the arm too). The screen is no longer a
  separate mount: the case's bottom has a console at the front, two cheeks and a floor, and the screen's plate
  lies on it at 45°. No arm, no bracket, nothing on the idler, nothing below the case's floor. Power comes up
  through the console's floor at the front corner by the bed extrusion. The case beside the idler is back where it
  was. Unprinted.
- **Screen set into the front case** (the owner, 2026-12-26: the console was "hanging way off the front"). The
  case has no front wall now. Its two side walls run forward from where the Y idler starts, and the screen's
  plate, the LCD and the front frame close the front between them, leaning back 25° where the mount in use is
  45°. The case's foot is 0.6 mm behind the idler's face (the console reached 44 mm past it), the screen's top is
  11.8 mm above the lid, and nothing is lower than the case's floor. The lid's row of fifteen slots went with its
  front edge: the air comes in through twelve slots in the floor under the screen's foot. The power opening is
  in the floor in front of the Pi's edge. The upper pair of the front frame's screws are M3×30. The DSI ribbon
  stays inside the case and lies across GPIO pins 13 to 26, which is clear of what kevin has on the header as
  long as the filament sensor's 3.3 V is on pin 1 and a relay stays off GPIO27. Unprinted.
- **Camera arm** (the owner, 2026-12-26; dropped later the same day, see "The camera arm on the idler is gone"). The arm the camera hangs from bolts to the side of the Y idler where
  the front case now stands. `parts/camera-arm/` takes the idler's front face instead, on two M8×50 in place of
  its M8×30, and keeps the same hinge for the 3DO camera's housing or the C920 adapter. The cable is zip-tied to
  the arm and goes under the front case to the baffle. (It had two pegs to wrap the spare cable round for an
  hour; the owner dropped them.) Unprinted. The power supply's front cap can hold the camera instead, see below.
- **Earlier power supply mount** (2026-12-26, superseded on 2026-12-27). That design had two end brackets
  that hold the UHP-350 15 mm further from the Y axis and 15 mm higher than Aldoale's supports do, on the same
  M6 and M3 screws. The supply's underside goes from 10 mm below the extrusions' underside to 5 mm above it. The
  front cap is Rat Rig's Y idler itself (the owner: "the exact same shape"), solid: logo, every screw hole, the
  belt's slot, the pulley's pocket and the slot for the extrusion are filled. It stands 15 mm from the idler,
  which the owner asked for as room for the accelerometer and its wire, the same height, fronts level; the same
  15 mm lane runs on behind it over both brackets, clear down to 33 mm above the extrusions' underside. Because
  the cap is solid the supply sits 11.3 mm further back than my reading of where it is now. The camera can hang
  from the cap (the owner: a more seamless way than the other mounts). I first drew the arm as one piece with
  the cap; the owner called that gross and its printability criminal, and asked for a removable arm and no
  supports. It is now a part of its own on two M3×16 in the cap's face, and prints lying on its lower edge,
  17 mm tall: pivot 58 mm in front of the idler's face, 14 mm above the bed, 69 mm to the supply's side of the
  bed's centre line, looking straight back. Where the accelerometer sits and how far down it hangs is not known
  to me. Unprinted.
- **Earlier rear fit** (2026-12-26, superseded on 2026-12-27). Aldoale's back cover and side door were placed on the
  new rear bracket in the model: they go on, and the cover ends 5 mm short of the Y motor cage's rear end. His
  files are exported pulled apart along the supply (cover and door 43.8 mm, front cover 100 mm);
  `tools/checks/psu_back_cover.py` holds the numbers. His IEC support would not download and is unseen.
- **Rear case bottom, after its first print** (2026-12-26). The owner printed the bottom; the nuts were obnoxious
  to get in. The audit (issue #31) found why for the board's four: the slots started 0.5 mm above the floor with
  a square edge. All eight slots are now 3.0 mm tall with a flared entrance, and the board's sit on the floor.
  The printed bottom is the earlier form; the new one is unprinted.
- **Front case, the same nut slots** (2026-12-26, the owner's instruction). All fifteen slots of the bottom (lid,
  relay, Pi, screen) are deeper and open out toward their mouths, and the relay's sit on the floor, which makes
  its screws M3×8. Unprinted, as the whole front case is.
- **Cases against the frame's own hardware** (2026-12-26, issue #28). `tools/checks/case_on_frame.py` moves each
  bottom from its place and lifts each lid against the corner plate, its bolt heads, the extrusions, the cast
  bracket and the idler. Three things changed: the front lid is notched round the corner plate's two upper bolt
  heads, which held it down; the front bottom's wall steps out 7 mm behind the idler, without which it could not
  be put on; the rear case's two rear baffle insert holes are cut through the lid-screw block that closed them
  (the printed bottom has the closed one: M3×6 there). Both lids need the cable baffle out of its seat first.
- **The bed's travel, corrected** (2026-12-26, issue #30). `tools/checks/travel.py` is now the one model of the
  bed, its carriage, the screws under it and the belt mount, and `docs/frame-geometry.md` has the table. The
  bed's front edge reaches 157.4 mm forward of the cross piece at Y 185, not 142.6: the carriage block runs over
  the idler's low part. The screen is clear by 8 mm or more. Both camera arms are closer to the bed than their
  READMEs said (0.8 mm for the one on the cap, 5.0 mm for the one on the idler, a C920 clear to 15° of lean, not
  30°).
- **Retired camera mount on the Z riser** (2026-12-26, the owner: a camera like Biny's Webcam mount for V-minion, Printables
  763681, "the front side of the 3060 Z riser vertically pointing at the bed"). The old bracket used a strip
  on one T-slot of the riser's front face. Biny's OV5640 tray and cover stood upright between its two lugs and turned
  to face the bed. That version used two M6 into T-nuts and two M3×8 into inserts. [K14](decisions.md#camera) supersedes it.
  Redrawn the same day, when the owner named the spool holder (DJ_Designs', on the face's other slot) and the LED
  strip's place (the riser's side slot facing the bed): a spool on that holder hangs with its flange 21.2 mm in front
  of the riser's face and covers this slot, and the first drawing stood 24 to 30 mm out. The housing now stands
  beside the plate, at the riser's corner nearer the bed, 16.9 mm out at most. Not known: how high the holder sits,
  the lens.
- **The camera arm on the idler is gone** (2026-12-26, the owner: "ditch the one that mounts to the Y idler").
  The camera's mount is the arm on the power supply's cap. `parts/camera-arm/` is in the history.
- **The arm on the supply's cap is gone too, and the cap is narrower** (2026-12-26, the owner: "remove the old
  camera mount off the front of the uhp350, cleanup unnecesary holes!" and "why is the block in front of that
  uhp350 so chonky?"). At that point the OV5640 was on the Z riser. The cap has no hole in its face, ends 4.5 mm
  beyond the supply (it was 16.4) and is 45.3 mm wide (57.2). Its chamber for the DC leads, which was open at
  the top over a strip beside the supply's end, has a roof.
- **The cap is gone: Aldoale's front cover goes on the new front bracket unchanged** (2026-12-26, the owner: "you
  didn't use any of the front (dc) part of aldoales mount why? it would be better to combine"). It had never been
  tried. It clashed only with the two tongues that keyed the cap. `parts/psu-mount/` is now two brackets, his
  supports' places and plate lengths moved 15 mm out and 15 mm up; all four of his covers stay; the supply is back
  where it is today along the extrusion.
- **The supply in the checks is Mean Well's own model now** (2026-12-26, the owner: "why no actual uhp350 model?").
  Base 2.0 mm thick, four open mounting notches where the brackets' screws are, DC terminal block against the
  base's side at the front end. No clash with the brackets or Aldoale's covers.
- **The whole machine as a SolidCraft design is in `cad/`** (2026-12-26, the owner: "you didn't save the
  solidcraft file in the repo?"). `cad/kevin-printer.sc`, 90.6 MB, with Squirrelbrain's machine, the third-party
  parts kevin carries and Mean Well's model inside it as they are, and the recipe that exports the print files.
  It had been kept out because the README said no third-party file is here; that was my sentence, not the
  owner's rule ("this is not a rule", "you're not the copyright police").
- **X motor cage for the 9 mm belt** (2026-12-26, the owner). `parts/x-motor-cage-9mm/` is Dan Cernogorsky's 9 mm
  cage with the two holes and square-nut slots Squirrelbrain's drag chain base bolts to, and a 0.5 mm pad under
  it. Unprinted. The rest of Dan's mod (back plate, belt grabber, idlers) is used as it comes.
- **Camera pivots 15 mm further forward** (2026-12-26, the owner). Both arms: pivot 73 mm in front of the idler's
  face. The arm on the cap is 6.3 mm from the bed plate at Y 185, the one on the idler 10.2 mm, and a C920 is
  clear to 30° of lean on either.
- **Power supply: nuts and leads** (2026-12-26, the audit's issues #24 and #25). The UHP-350's mountings are open
  slots, not threads (Mean Well's drawing): the plates now hold a hex nut at each, slid in from the plate's end,
  and the screws are M3×8 from the supply's cover side. Its DC leads leave through its front end, which the
  solid cap had shut: the cap has a chamber in its hidden rear face, open below, and the leads run under the
  idler to the front case. Unprinted.
- **Decision record** (the owner, 2026-12-26, for an outside audit). `docs/decisions.md` gathers the decisions
  of 2026-12-22 to 26 with their reasons and evidence. `tools/verify.py` rebuilds every part (all the print files
  came out byte for byte the same) and `tools/checks/` holds the clash checks with their output.
- **Mods named by the owner** and added to the README's list with their authors and licences: DJ_Designs'
  front-mounted spool holder, andre2000's Neopixel holder and Biny's diffuser for the 3030 slot, Squirrelbrain's
  EVA 3 front-fixed mod, Aldoale's slim support for the UHP-350 power supply, and 6d6178's fixed frame mount for
  Squirrelbrain's Y-axis drag chain.

---

RatRig V-Minion, cartesian. Named `hellonurse` until 2026-11-28; the files were `printer-hellonurse.cfg`, `toolhead-hellonurse.cfg` and `docs/hellonurse.md`, and older commits and pull requests use that name.

**The wiring and pin tables here were first read from the config files, their history and BigTreeTech's documents.** On 2026-11-28 the owner wired the machine to a new host and it was brought up the same day: Klipper connects, all three axes home, both heaters are tuned and a test run passed (see "Bring-up results"). It has not printed yet; the probe's Z offset is still a placeholder.

## Hardware, per config

| Part | What the config says |
|---|---|
| Mainboard | BTT SKR 2 (STM32F429, confirmed by the chip's USB name and its MCU report) from 2026-12-24, the owner's spare, with five TMC2209s. Until then a BTT SKR Mini E3 V3.0 (the owner said so on 2026-11-28 and the board's boot message confirmed it). The config has swapped boards before: it used this board's pins until 2024-02-04, was converted that day to a BTT SKR Pico (RP2040 `gpioNN` pins) and tuned on it for ten days, and was converted back on 2026-11-28 without a machine to test on. |
| Host link | USB (`/dev/serial/by-id/usb-Klipper_stm32f429xx_…-if00`) from 2026-12-24; Pi UART through the SKR Mini's TFT header before |
| Toolhead | EVA3 "Squirrelbrain" mod, Orbiter 2 extruder (the owner; this row said Sherpa Mini until 2026-12-25, as the config's header did until 2026-12-17), CHC V6 hotend, two 5015 part-cooling blowers (the owner, 2026-12-24; staying with the Dragon HF), 0.4 mm nozzle (a 0.3 mm from 2026-12-03 to 2026-12-19, taken out because it clogged too easily, the owner) |
| Probe | BLTouch, also used as the Z endstop |
| X/Y homing | Sensorless (TMC2209 virtual endstops), 40 mm/s |
| Motors | X and Y: OMC 17HM19-2004S (0.9°, 2.0 A, 46 N·cm), fitted by 2026-12-24 (the owner). Z, and X and Y before: OMC 17HM15-0904S (0.9°, 0.9 A, 36 N·cm) per the config comments; RatRig's parts list specifies 1.8° motors of 61 oz·in (43 N·cm). Z is belted: 16-tooth pulley driving an 80-tooth one, 8 mm of travel per motor turn. |
| Drivers | TMC2209. X and Y at 1.7 A from 2026-12-24 (the new motors and the SKR 2; see the plan below), Z 0.8 A, extruder 0.85 A; X and Y still home at 0.6 A, set by the `G28` macro, to be re-measured. Before: 0.8 A on X/Y/Z since 2026-12-17, 0.6 A before that. At 0.8 A the motors got almost too hot to touch late in a 56-minute print (the owner); the frame parts are PETG. The EVA toolhead uses ABS. |
| Accelerometers | Two permanently connected BTT ADXL345 V2.0 boards on USB. Toolhead measures X and Z, bed measures Y. |
| Bed | Fabreeko HoneyBadger, 180 W heater at 24 V (the owner, 2026-12-24), so the supply is 24 V. It draws 7.5 A, within the 10 A BTT allows on an SKR 2's bed output. |
| Extras | Filament switch sensor (not plugged in on 2026-12-24, the owner), filament unload button, 14-LED neopixel strip with LED effects |
| Power | No power relay from 2026-12-24 (the owner: "if it's on it's on"). Until then a relay on the Pi's GPIO27 switched the supply through Moonraker's `[power printer]`. |

## Planned hardware changes, 2026-12-22

The owner's plan. By 2026-12-24 the X/Y motors were fitted and the SKR 2 was on the Pi's USB, and the config moved to both that day (`printer-configs` branch `kevin-skr2`). The belt and the Dragon HF are not recorded as fitted.

| Change | Replaces | Not yet recorded |
|---|---|---|
| New X and Y stepper motors: StepperOnline (OMC) 17HM19-2004S, the owner, 2026-12-22. Per [StepperOnline's listing](https://www.omc-stepperonline.com/nema-17-bipolar-0-9deg-46ncm-65-1oz-in-2a-2-9v-42x42x48mm-4-wires-17hm19-2004s): 0.9°, 46 N·cm, 2.0 A per phase, 1.45 Ω, 42 × 42 × 48 mm, 4 wires | The OMC 17HM15-0904S on X and Y (0.9°, 0.9 A, 36 N·cm; Z keeps its motor) | Phase inductance (not on the listing page); whether the 48 mm body clears the frame |
| A BTT SKR 2 (STM32F429), the owner's spare, on USB (the owner, 2026-12-23; on the Pi's UART from 2026-12-24, see "SKR 2 firmware and host link"). It replaced the earlier plan of an SKR Pico: the SKR 2 has a heatsink on each driver and, in this case, its drivers sit better for cooling | The SKR Mini E3 V3.0 | Board revision (silkscreen code HY1904 or later = Rev B); driver modules: the owner has TMC2209s and TMC2240s; mounting in a case built for the SKR Mini |
| A 9 mm GT2 belt on X (the owner, 2026-12-23); Y not mentioned | The X belt (its width is not recorded) | Pulley tooth count; 9 mm pulley, idlers and the belt ends on the carriage |
| A Phaetus Dragon HF hotend | The CHC V6 | Toolhead mount for the EVA3, heater cartridge (thermistor: a 3950) |

What each one means for the config:

- **Motors:** still 0.9°, so `full_steps_per_rotation: 400` stays and one skipped step is still 0.4 mm. The rated current more than doubles (2.0 A against 0.9 A), so `run_current` on X and Y needs a new value chosen below the rating and within what the drivers can carry without a fan (plan, the owner, 2026-12-24: **1.7 A on X and Y, on TMC2209s, with 2510 fans added to the enclosure for the drivers**; without the fans, 1.2 A). A TMC2209 sets current in 32 steps; with 0.110 Ω sense resistors (check the modules read `R110` and that `sense_resistor` matches) the top step is 1.77 A RMS and the next 1.71 A, so 1.75 A would round to the maximum and 1.7 A sits one step below it, for about 39 N·cm of holding torque. 1.8 A would need TMC2240s (to 2.12 A) and their DIAG0 wiring for about 5% more. At 1.7 A the motors run at 85% of their rating, so check their temperature after a long print. Z (0.8 A, its 0.9 A motor stays) and the extruder (0.85 A, Sherpa Mini motor unchanged) keep their currents; the 0.8 A now set is not a guide, because it was already close to the old motors' limit. The sensorless homing thresholds and the 0.6 A homing current under "Sensorless homing" have to be measured again: stall detection depends on the motor's resistance and current, both of which change.
- **SKR 2:** every pin changes (Klipper's `generic-bigtreetech-skr-2.cfg` is the starting point), and Klipper is built for the STM32F429 with the board's bootloader offset, crystal and USB, checked against that file before building. Driver power goes through a MOSFET, so the config needs `[output_pin motor_power]` on PC13 set to 1 or no motor is powered. The host link is USB, so `[mcu]` takes the board's `/dev/serial/by-id/` path and the UART wires to the TFT header go. Driver slots (2026-12-24): the five sockets sit in one row along the board's top edge, about 21.7 mm apart, labelled X, Y, Z, E0, E1 from the left. Socket assignment and fan (the owner, 2026-12-24, replacing earlier layouts the same day): **X, Y, empty, Z, extruder** from the left, all TMC2209s, with one 2510 blowing straight down, centred over the gap between sockets 1 and 2, so both 1.7 A drivers sit about 10.9 mm from its centre, under the blade ring rather than the hub. About a third of each heatsink's width is outside the 25 mm fan's outline; a 30 or 40 mm fan would cover both. The lid's exhaust fan hangs over socket 5 and about a third of socket 4 (the owner), so the low-current Z and extruder sit under it and nothing else is mounted there. X and Y keep their own sockets, DIAG jumpers (X-STOP PC1, Y-STOP PC3, as the current config) and plugs (XM, YM); Z moves to the E0 socket (E0M, label the cable) and the extruder to E1 (E1M). Fit DIAG jumpers only under sockets 1 and 2. Fan mount: `parts/kevin/skr2-driver-fan/` (drawn 2026-12-24, unprinted), a bracket under the board's two top mounting screws holding the fan flat over that gap, 6 mm above the heatsinks (board top 4 mm above the case base, drivers 22 mm tall with 13 mm heatsinks, 53 mm from the base to the lid's underside, the owner's measurements); motor cables bent toward the case wall below about 30 mm; FAN4 and FAN3, beside the motor connectors, are always on at the supply voltage: BTT's SKR 2 manual lists "two normally closed fans (non-controllable)" besides the three PWM fans, so the 24 V Winsinn 2510 (1.95 CFM, 0.04 A) goes on FAN4 and runs whenever the printer is powered. Jumpers, per BTT's manual, checked against the owner's photo of this board on 2026-12-24: every socket already has its single UART-mode jumper (the middle of the pin block beside each socket's capacitor), no microstep or SPI jumpers are fitted, and no DIAG jumpers are fitted; DIAG jumpers (the 2-pin position at the left of each socket, beside the capacitor) go on sockets 1 and 2 only. The owner never got sensorless homing to work on this board before; the missing DIAG jumpers would explain it, since without them the stall signal never reaches the endstop pin. Also check that each X/Y module's DIAG pin is present and uncut (it is often cut for boards that wire DIAG to the endstop permanently). The 5V SEL jumper (marked "USB VDD") has to be on the two pins at the VDD end for the 12-24 V supply; on the USB end the board runs its logic from the Pi's USB power. In the photo it appears to be on the VDD end. TMC2240s give about the same current (2.1 A against 2.0 A RMS) but report their temperature, which is the gauge for how far the current can go; they use software SPI (MISO PA14, MOSI PE14, SCK PE15, chip select on each slot's UART pin) and stall on DIAG0, which is on a separate 2-pin row of the module: whether the SKR 2's sockets have holes for that row is not checked, and without them DIAG0 needs a wire to the endstop pin. Step rate is no limit: kevin peaks near 300,000 steps/s (640 steps/mm, 300 mm/s on a diagonal), and Klipper's benchmark for the same core is about 2.6 million with three steppers. From 2024-02-04 to 2024-02-14 the config ran on an SKR Pico; that version (`printer-hellonurse.cfg` at `fbb5bcc` in `printer-configs`) is no longer the starting point.
- **X belt:** `rotation_distance: 40` stays only if the new X pulley is again 20 teeth (2 mm pitch × 20). The wider belt is stiffer, so X's resonance moves: input shaping has to be measured again, after the motors and hotend are in, since all three change the X axis. Sensorless homing on X is being re-measured for the motors anyway.
- **Dragon HF:** the hotend PID has to be retuned and `max_extrude_cross_section`, the flow limits in the slicer profiles and the probe's Z offset rechecked. The Dragon HF gets a 3950 thermistor (the owner, 2026-12-22), so `sensor_type` goes from `ATC Semitec 104NT-4-R025H42G` back to `Generic 3950`; one of the spares in `parts-bin.md` will do. The two curves differ by about 14°C at 220°C (see the hotend update under "Bring-up results"), so the swap of curve and part has to happen together, followed by the PID tune.

## Wiring, per config

Where each cable goes on the SKR 2 for the config from 2026-12-24. Connector names and pins are from BigTreeTech's `BIGTREETECH SKR 2 PIN` drawing, the board's schematic and manual, and Klipper's `generic-bigtreetech-skr-2.cfg`. The SKR Mini E3 V3.0 wiring before then is in this file's history.

| Device | Connector | Pin in the config |
|---|---|---|
| Power supply | DCIN screw terminals (24 V) | |
| X motor | socket 1 (X), XM | `PE2` step, `PE1` dir, `PE3` enable, `PE0` UART |
| Y motor | socket 2 (Y), YM | `PD5`, `PD4`, `PD6`, `PD3` |
| (none) | socket 3 (Z) empty | |
| Z motor | socket 4 (E0), E0M | `PD15`, `PD14`, `PC7`, `PC6` |
| Extruder motor | socket 5 (E1), E1M | `PD11`, `PD10`, `PD13`, `PD12` |
| X and Y stall signal | DIAG jumpers under sockets 1 and 2 only, to X-STOP and Y-STOP | `PC1`, `PC3` |
| Driver power | on the board | `PC13` (`[output_pin motor_power]`, must be 1) |
| Hotend heater | HE0 | `PB3` |
| Hotend thermistor | TH0 | `PA2` |
| Bed heater | BED screw terminals | `PD7` |
| Bed thermistor | TB | `PA1` |
| Part cooling fan | FAN2 | `PB5` |
| Hotend (heatbreak) fan | FAN1 | `PB6` |
| Electronics (lid exhaust) fan | FAN0 | `PB7` (`controller_fan`, 50%) |
| 2510 over the X/Y drivers | FAN4, always on | not in the config |
| BLTouch control: brown GND, red +5V, yellow control | SERVOS (GND, +5V, PE5) | `PE5` |
| BLTouch trigger: black GND, white trigger | Probe (GND, PE4) | `^PE4` |
| LED strip, 14 LEDs | RGB (GND, PE6, +5V) | `PE6` |
| Filament sensor, filament-sense wire | Raspberry Pi header, GPIO6 (pin 31) | `rpi:gpio6` |
| Filament sensor, unload-button wire | Raspberry Pi header, GPIO5 (pin 29) | Moonraker `[button filament_unload]` (`moonraker/moonraker-kevin.cfg` in `printer-configs`) |
| Filament sensor, power and ground | Raspberry Pi header, 3.3V (pin 1 or 17) and GND (pin 30 or 34) | |
| Host link | USB, board to Pi | `/dev/serial/by-id/` path |

- **BLTouch plugs.** The five-wire lead was split into a 3-pin plug for SERVOS and a 2-pin plug for Probe (2026-12-24). Seen from above with the motor plugs on the far edge, SERVOS reads GND, +5V, PE5 from the left and Probe GND, PE4; the signal is on the square pad (pin 1) at the right of each.
- **DIAG jumpers** connect each driver's stall output to one input: sockets 1–3 to X-STOP, Y-STOP and Z-STOP, socket 4 to E0DET (`PC2`) and socket 5 to E1DET (`PA0`) (BTT's schematic). Fit them under sockets 1 and 2 only. A jumper on a socket whose input has a switch plugged in makes that switch unreadable.
- **Motor directions** keep the inversions the SKR Mini config had, on the assumption that the plugs are wired the same (both boards label the pins 2B 2A 1A 1B). Check each axis with a short move before homing.
- **Fans run at the supply voltage, 24 V** (the bed's 24 V heater fixes it). The part fan and heatbreak fan plugs were found swapped on 2026-11-28 on the old board. On the SKR 2 the first config had the part fan on FAN0 and the lid exhaust on FAN2, the other way round from the plugs; on 2026-12-24 a temporary config drove FAN0, FAN1 and FAN2 one at a time while the owner watched (FAN0 lid exhaust, FAN1 hotend, FAN2 part), and the pins were swapped to match (printer-configs #28).
- **The filament sensor is an Orbiter filament sensor with four wires:** ground, 3.3 V, filament sense and unload button (its config file in this repository's history is the Orbiter sensor's, v2.2.04). Both signals are on the Pi's own pins: Klipper reads filament sense through the host MCU service (`[mcu rpi]` in `printer-common.cfg`), and since 2026-11-30 Moonraker reads the button (see "Filament button" under Host). So the sensor must be powered from the Pi's 3.3 V pin, not 5 V: the Pi's inputs are not 5 V tolerant. The owner's harness is red, blue, green and yellow. The designer's page (orbiterprojects.com, read 2026-11-28) gives blue as ground, red as 3.3 V, green as filament sense and yellow as unload, so green goes to GPIO6 and yellow to GPIO5. Not yet checked against the sensor board itself.
- **No power relay** from 2026-12-24. The idle timeout, `PRINT_END`, cancel and `COOLDOWN` still run the cool-down check in `macros-printer_power.cfg`; on kevin it now only turns the part fan off once the hotend and bed are below 50°C, because `_Printer_Variables` has no `powerrelay`.

### SKR 2 firmware and host link

From the night of 2026-12-24 the board talks to the Pi over a UART, not USB (the owner: the SKR 2's USB-A socket and its cables were unreliable). It uses the TFT header's USART1: Pi pin 8 (TXD) to PA10, pin 10 (RXD) to PA9, pin 6 to GND. The header's +5V and RST are not connected. Klipper's `[mcu]` is `serial: /dev/ttyAMA0`, `restart_method: command` (printer-configs #25), at `baud: 500000` from later the same night (#26). The Pi was already set up for it from the SKR Mini days: `enable_uart=1`, `dtoverlay=disable-bt`, no serial console, and `pi` in `dialout`.

- **Wires, checked 2026-12-24.** The first two attempts had them on the wrong header pins, not just swapped. Test method: a temporary `[output_pin]` on PA9 and a `[gcode_button]` on PA10 in the host's `printer.cfg`, with `pinctrl` on the Pi, driving each line from one end and reading it at the other. Drive the Pi's TXD with `pinctrl set 14 op dh`/`dl`; a serial break (pyserial `break_condition`) never showed on PA10, even with good wiring.
- **Bootloader: Katapult** (`~/katapult`, `v0.0.1-115-g3b973a4`, config `~/firmware-configs/katapult.skr2`: STM32F429, 8 MHz crystal, `Serial (on USART1 PA10/PA9)` at 500000, application start 32 KiB, double press of reset enters it). First installed at 250000; rebuilt at 500000 the same night so Klipper and Katapult share one baud (the owner: two rates was a hack), installed by flashing the new `deployer.bin` through the old Katapult (`flashtool.py -b 250000 -f deployer.bin`), with no power cycle. It went on through Katapult's deployer: `deployer.bin` was written to the microSD card with `flash-sdcard.sh`, and BTT's bootloader ran it at the next power cycle. **BTT's SD-card bootloader is gone.** BTT does not publish it, and there was no way to back it up first. If Katapult is ever lost, recovery is through the board's 4-pin SWD header (an ST-Link, or OpenOCD on the Pi's GPIO).
- **Klipper** v0.14.0-7, built with `~/firmware-configs/config.skr2-uart` (as the old USB build, `config.skr2`, but with USART1 PA10/PA9 at 500000), output in `~/klipper/out-skr2-uart/`. The 250000 configs are kept as `config.skr2-uart-250000.bak` and `katapult.skr2-250000.bak`; their builds were deleted.
- **Baud rate.** Klipper's batch mode on this config, at 250000, measured the link at 26% busy on long moves at 500 mm/s, about 45% on print-like curves at 300 mm/s, and about 68% on curves of 0.5 mm segments at 500 mm/s and 10000 mm/s² (move times estimated, ±10%). Idle polling alone is about 1.4 kB/s. 500000 doubles the headroom: both the F429 and the Pi's UART divide it exactly, and the owner twisted the wires. After the change the error counters stayed flat (9 retransmits and 5 invalid bytes, all from the start-up handshake). Klipper's FAQ recommends 250000 for every board; the reason given is that it works everywhere, which says nothing against this pair. The board arrived with Klipper v0.12.0-60 and ran a USB build of v0.14.0-7 for the first day.
- **To update** (no power cycle, which on this printer would take the Pi down too): `~/firmware-configs/flash-skr2.sh [klipper.bin]` on the host. It stops Klipper through Moonraker, asks the running Klipper to jump to Katapult (`flashtool.py -r`) and flashes, both at the `[mcu]` baud from `printer-kevin.cfg`, then starts Klipper again. `REQUEST_BAUD=` and `KATAPULT_BAUD=` override either baud (needed when the running firmware and the config differ, as during a baud change) and `NO_START=1` leaves Klipper stopped. Tested on 2026-12-24: the manual steps twice at 250000, and the script at 500000 after Katapult was rebuilt; each came back ready.

## Sensorless homing

X and Y home on the TMC2209 stall signal at 40 mm/s with no retract. Measured on 2026-11-28 on this board at 0.6 A, by homing from 30 mm away and counting how far the motor was driven before the signal fired (the difference from 30 mm is how far it ground against the end; one skipped step of these 0.9° motors is 0.4 mm):

| `driver_SGTHRS` | X | Y |
|---|---|---|
| 165 and above | fires within 1 to 2 mm of starting | fires within 1 to 2 mm of starting |
| 162 | fired early once, mid-travel | not tried |
| 160 | not tried | homes, 0.3 mm over |
| 150 to 159 | homes, 0 to 0.6 mm over | homes, 0.1 to 0.4 mm over |
| 140 to 147 | homes, 0.4 mm over | homes, 0.4 mm over |
| 135 to 138 | 0.8 mm over; the owner heard about three skips at 135 | 1.2 mm over |
| 130 | not tried | 1.6 mm over |

- **X is set to 150** (was 135, tuned on the other board). Eight homes at 150, three of them from 150 mm away, all finished within 0.4 mm with no early trigger.
- **Y stays at 145.** Five homes, two from 150 mm away, each 0.4 mm over.
- The usable window is about 20 counts wide on both axes. If homing starts stopping short or grinding again, repeat the sweep: `~/sg_sweep.py <x|y> <distance> <values...>` on the host sets each value live with `SET_TMC_FIELD`, homes, and prints the distance driven. It suppresses the `safe_z_home` lift, so Z does not move.
- **A home sent within a second of a move on the same axis ends at once, without moving.** Klipper then takes the axis to be at its end wherever it is. Measured on X at threshold 150 after a 100 mm/s move: 3 of 3 homes false with a pause of 0, 250 or 500 ms, none of 3 with 1000 or 2000 ms. The threshold makes no difference (false at 130, 135, 140, 145 and 150), nor does the speed of the move before (false after 20 mm/s), and Y does the same. Three of these in a row walked X 90 mm at a time into its left end during testing.
- **`[gcode_macro G28]` in `printer-kevin.cfg` therefore waits 2 s before every home.** With it loaded, five `G28 X Y` sent straight after a 100 mm/s move all reached the ends, and so did a full `G28` straight after a 200 mm/s move. The check is `~/sg_aftermove.py` on the host; it only shows the fault with the macro removed.
- Both ends were confirmed only by the owner's report that X reached its end. Which physical end each axis homes to has not been written down.
- **Interpolation, 2026-12-19 (printer-configs PR #13).** The owner turned the drivers' 256-step interpolation on for X, Y and Z, to reduce noise and vibration. At 64 microsteps its systemic error is about 0.0006 mm on X/Y, smaller than a belt's own tolerance. The stall thresholds above were tuned with interpolation off and were to be retuned with it on (the owner chose that over a workaround in the `G28` wrapper). This is another change made while the layer lines are still unexplained.
- **Homing check, 2026-12-19, no retune needed.** It ran with interpolation on, full acceleration, 0.6 A homing and the thresholds unchanged at 150 / 145. Each axis was homed, moved to 90 mm and homed again three times, the third straight after a 200 mm/s move, and the motor steps of each home were counted. X travelled 90.00, 89.80 and 90.00 mm, Y 96.00 mm each time. That is no early stop and no grinding; X varied by 0.2 mm. Script: session scratchpad `homing/check.py` (Moonraker `GET_POSITION` before and after each home).


### SKR 2 and new motors, X, 2026-12-24

Measured with the 17HM19-2004S on the SKR 2, at the `G28` macro's 0.6 A homing current, by homing from 30 mm away and counting motor steps (640 per mm), with each result checked on the camera:

| SGTHRS | Travel from 30 mm (mm) | Reading |
|---|---|---|
| 200, 255 | about 1 | stops at once |
| 150 (the old value) | 24.5, 28.0, 32.0 | stops early |
| 130 | 29.9, 30.0, 30.3 | reaches the end |
| 110 | 30.4, 30.4, 30.4 | reaches the end |
| 90 | 30.4, 30.4 | reaches the end |
| 70 | 30.4, 31.4, 31.6 | grinds |

`driver_SGTHRS: 110` is set (printer-configs PR #20). Five homes at 110, each straight after a 200 mm/s move, read 30.6, 30.4, 30.4, 30.4, 30.4. After the speed runs below, with the motor warm, the same check read 31.2 twice, about 0.8 mm (two 0.4 mm skips) more push than cold. Watch for that drift; 120 would sit further from the grinding side. Y is not retuned yet.

Mistake to avoid: an early false stall followed by the test's 30 mm back-off moves walks the toolhead away from the end, which looks like homing in the wrong direction. X's direction was wrongly inverted for that reason (PR #18) and put back (PR #19); `PE1` is right, and X homes away from the Z column.

**X speed runs, 2026-12-24:** X only, five round trips per step between X 20 and 160 (30 and 150 for the last steps), then a home from 30 mm away to count lost steps. Clean at 300 mm/s and 5000 mm/s², 400 and 10000, 500 and 10000, 600 and 15000 (three times). Lost steps at 700 and 20000 (10.8 mm), 700 and 15000 (28 mm) and 600 and 20000 (26 mm): once these motors drop out of step they lose a lot at once, so the margin to the frame ends matters. The X input shaper's fitted ceiling (about 14700 mm/s²) is about where the motor's limit is too. The config limits were raised once Y had been tested (below).


### SKR 2 and new motors, Y, 2026-12-24

Y moves the bed. Its direction was confirmed with the bed accelerometer (mapped to a +Y command on 2026-12-18): a −Y command gave a negative first pulse, and the move lasted as long as it should. Homing carries the bed back, away from the camera. Stall threshold, same method as X:

| SGTHRS | Result |
|---|---|
| 180, 200 | stops at once |
| 165, 158 | stops partway (about 36 mm short; 28.4 from 30) |
| 150 | 30.1, 30.4, 30.4 |
| 145 | 30.1, 30.4, 30.4; then 30.4 ×5 straight after 200 mm/s moves |
| 140 | 30.4, 30.4, 30.4 |
| 120 | never triggered: the home ran its full 286 mm with the bed against its end, about 7 s at 0.6 A. Do not test below 140. |

`driver_SGTHRS: 145` stays. Y's band is narrower than X's (about 140–155 against 90–130).

**Y speed runs:** the bed between Y 30 and 150. Clean at 300/5000, 400/7500, 500/10000, 600/10000 and 500/12500; lost about 29 mm at 600/12500.

**Limits:** Klipper's `max_velocity` and `max_accel` are shared by X and Y (mainline v0.14 has no per-axis limits; Kalico's `limited_cartesian` would allow them), so they are set from Y with a step of margin: **500 mm/s and 10000 mm/s²** (printer-configs PR #21, 2026-12-24). The input shapers in SAVE_CONFIG predate the new motors, and Y's fitted ceiling was about 7700 mm/s²: re-measure input shaping before printing near the new limit.

**Driver over-temperature at 1.7 A, 2026-12-24.** With the 2510 not yet fitted (the owner), the Y driver reported over-temperature (`ot=1`, over 150°C) while holding still at 1.7 A during `SHAPER_CALIBRATE`'s X sweep, after the day's homing and speed runs; Klipper shut down. X and Y now run at **1.2 A** until the fan is in (printer-configs PR #22). Rechecked at 1.2 A: X clean to 600 mm/s at 12500 mm/s², Y to 600 at 10000, so the limits stand.

**Input shaper, 2026-12-24** (1.2 A, saved in SAVE_CONFIG): X `mzv` at 90.6 Hz (0% vibration left; smoothing allows about 24000 mm/s²). Y `3hump_ei` at 87.2 Hz: Y has a large peak at about 58 Hz and another at about 120 Hz, and only 3hump_ei covers both; its smoothing limit is about 5000 mm/s², so **print accelerations on Y above about 5000 mm/s² trade detail for speed**, whatever the motor allows. The 2026-12-06 Y measurement had a similar pair. Data: `/tmp/calibration_data_{x,y}_20261224_182213.csv` on the host (lost at reboot).

**Z and BLTouch on the SKR 2, 2026-12-24.** Z direction confirmed on the camera (a −40 mm move lowered the gantry; +Z is up, `!PD14` as on the old board). BLTouch: pin down and touch mode read open; pin up then touch mode reads TRIGGERED (Klipper's own check, needing both the PE5 control and PE4 trigger wires). `G28 Z` homed on the probe from near the top of the column (about 149 mm down). `PROBE_ACCURACY` with 10 samples at the home point: range 0.0069 mm, standard deviation 0.0019 mm. The Z offset (3.259) has not been rechecked against the nozzle; the owner expects it to be fine.

**Z speed runs, 2026-12-24.** `SET_VELOCITY_LIMIT` cannot raise Z's limits, so a temporary `[printer]` block in the host's `printer.cfg` lifted them (100 mm/s and 5000, then 200 and 10000; Klipper refuses a `max_z_accel` above `max_accel`), and was removed afterwards (`printer.cfg.pre-z-ladder-2026-12-24` is the copy from before). Five round trips between Z 40 and 150 per step, then a probe from Z 10 at the same point. Clean from 40/800 to 100/5000 in two separate runs (probe within ±0.008 mm). At 120/6000 the gantry slipped down; the checks after it failed with "Probe triggered prior to movement", which the test script did not catch, so it ran on to 200/10000; the slip measured 8.5 mm at the end, with the nozzle a few mm above the bed at an indicated Z 10. Limits set to **80 mm/s and 3000 mm/s²** (printer-configs PR #24; were 40/800). A Z slip moves the nozzle toward the bed, so this keeps more margin than X and Y. Any Z test script must stop on a probe error.

## Limits and geometry

| Setting | Value |
|---|---|
| Travel | X -4…180, Y -6…185, Z -5…180 |
| Speed / accel | 300 mm/s, 5000 mm/s² since 2026-11-28 (200 and 2000 before), the highest level the ladder that day ran clean. X, Y and Z use the input shapers saved on 2026-12-18. The slicer profile decides how much of this is used. Homing has run at full acceleration since 2026-12-19; before that the `G28` wrapper capped it at 2000 mm/s². |
| Bed mesh | 35,5 → 175,160 |
| Hotend `max_temp` | 259°C with ATC Semitec 104NT-4-R025H42G since 2026-12-18. This preserves the previous cutoff of about 153 Ω. |
| Bed `max_temp` | 130°C |

**Speed test, 2026-12-19** (after 0.8 A motors, interpolation and the input shapers; the owner's other printer was printing on the same table). The test used `TEST_SPEED`'s pattern, homing X and Y from the bed centre at normal limits before and after, and compared motor step counts. A lost step on these motors is 0.4 mm.

| Run | X, mm | Y, mm |
|---|---:|---:|
| Home twice at rest (×2) | +0.003 / −0.002 | 0.000 / +0.002 |
| 5 passes, 300 mm/s @ 5000 | +0.40 | −0.002 |
| 5 passes, 300 @ 6000 | −0.30 | 0.000 |
| 5 passes, 350 @ 6000 | −0.10 | +0.002 |
| 20 passes, 350 @ 6000 | +0.70 | 0.000 |
| 20 passes, 300 @ 5000, rewritten `TEST_SPEED` macro | +0.400 (256 microsteps, exactly one skip) | 0.000 |

- Y lost nothing at any level.
- X comes back 0.1 to 0.4 mm off after hard motion, in whole full steps and in both directions, even at the lowest level. The 20-pass run's +0.70 is larger than any 5-pass run, as an accumulating loss would be, but it is a single run. So X at 350 @ 6000 is unresolved without someone listening at the machine.
- Limits stay at 300 mm/s and 5000 mm/s². The shaper fits would allow about 7,700 mm/s² on Y, so the motors, not the shapers, set the ceiling.
- The original `TEST_SPEED` read its positions 1 mm from the corner and re-homed X from there. That moved X's reference by −0.20, +0.90 and −0.34 mm with no pattern at all. It was rewritten the same day (printer-configs `macro-test_speed.cfg`).

## Config files

- `printer-kevin.cfg`: frame and machine in one file, including its own `_Printer_Variables`.
- `toolhead-kevin.cfg`

The host's `printer.cfg` includes, in order:

1. `printer-common.cfg`
2. `printer-kevin.cfg`
3. `toolhead-kevin.cfg`
4. `mainsail.cfg`
5. `macros-common.cfg`, `macro-test_speed.cfg`, `macro-heat_soak.cfg`, `macro-wipe_line.cfg`, `macros-lazy_homing.cfg`, `macros-printer_power.cfg`
6. `moonraker_obico_macros.cfg`, added by the Obico installer on 2026-11-29 (see "Host")

Nothing else is in it apart from the `SAVE_CONFIG` block. The bring-up block it carried on 2026-11-28 (startup switched off, placeholder PID values and Z offset) was removed the same day once the config and `SAVE_CONFIG` held the real values.

The host's `printer.cfg` also includes `plugin-kevin-mechanical-check.cfg` (from the owner's Codex session, 2026-12-18).

**Workarounds removed, 2026-12-19** (the owner's picks from a review):

- **Homing acceleration.** The `G28` wrapper no longer caps acceleration at 2000 mm/s². The stall thresholds were tuned at 2000 and are to be retuned at full acceleration with interpolation on. It still homes at 0.6 A, as Klipper's sensorless homing guide does.
- **`max_extrude_cross_section`** is back to Klipper's default (0.64 mm² for the 0.4 mm nozzle; it had been 2.0 for the prime line). `WIPE_LINE` caps its purge at that limit, so the thick part of the prime line now pushes about 5 mm of filament instead of 10.
- **Park lift** back to 15 mm (it was 5). The mesh correction now fades out by 10 mm, and with `fade_target: 0` it converges on the homing reference, so nothing pushes a park move past the Z limit.
- **One copy of the print-start flags.** `PRINT_START` reads them from `_Printer_Variables`. The copy written into `save_variables` at every boot is gone, along with the variables nothing read (`btemp` 65 there against 50 in `_Printer_Variables`, `etemp`, `warmonboot`, `retractspeed`, `bed_parked_low`). The host's `variables.cfg` still holds the old keys, unread.
- **No part fan while homing and probing.** `PRINT_START` ran it at 50% "to prevent ooze". kevin probes at 150°C, where nothing oozes, so it was only cooling the nozzle as it heated. The fan is now off until the slicer turns it on.
- **No extruder `hold_current`** (was 0.1 A). Klipper advises against setting one, and the Orbiter v2.0 guide's Klipper settings have none. Its other driver settings match kevin's: 0.85 A, 0.11 Ω, spreadCycle, TBL 0 / HEND 6 / HSTRT 7 / TOFF 4.


## Bring-up results, 2026-11-28

Everything below was measured from the host. The owner was at the machine and confirmed by eye what is marked so.

| Test | Result |
|---|---|
| Hotend PID at 200°C | Kp 17.623, Ki 1.130, Kd 68.730 |
| Bed PID at 60°C | Kp 59.906, Ki 1.536, Kd 584.086. The bed goes from 22°C to 60°C in about 85 s. |
| Hotend with the tuned values | 198°C in 35 s from a cooled hotend (start temperature not logged); overshoot to 204.8°C on the way up, then 199.2 to 200.2°C with the part fan at full |
| Bed with the tuned values | 59.9 to 60.1°C over three and a half minutes |
| Probe repeatability | 10 samples within 0.005 mm cold and 0.006 mm with the bed at 60°C |
| Z lifts of 50 mm at 10, 20 and 40 mm/s | The probe found the bed within 0.01 mm after each. Z keeps position at its full configured speed. |
| X/Y speed ladder, two passes of a full-bed pattern per level | Home position within 0.4 mm (one skipped step) after every level: 100, 150 and 200 mm/s at 2000 mm/s², 200 and 250 at 3000, 250 and 300 at 4000, 300 at 5000 |
| Bed mesh, 5×5, bed at 60°C | 0.38 mm between lowest and highest point, a steady slope: the right-hand side reads about 0.3 mm higher than the left |
| Part fan, heatbreak fan | Both seen spinning by the owner once the plugs were on the right sockets. The heatbreak fan output switches on above 50°C. |
| Unload button | Works. `UNLOAD_FILAMENT` heats the hotend to 185°C first (about 45 s from cold) and only then retracts, so nothing seems to happen at first. |
| Extruder | Retracted 105 mm on unload and took a 30 mm extrude at 200°C without an error. What came out of the nozzle was not looked at. |

**Probe Z offset: 3.308 mm**, from the owner's `PROBE_CALIBRATE` on 2026-12-03 after fitting the 0.3 mm nozzle (nozzle at 150°C, bed centre, saved with `SAVE_CONFIG`). The bed was not heated for it (21°C); the earlier values below were found with the bed at 60°C, so the first layer on a hot bed may want a small correction. Everything tuned on the 0.4 mm nozzle is to be redone: pressure advance (still 0), the flow caps in the slicer's filament presets, and the slicer's printer and process presets, which do not exist for 0.3 mm yet.

The 0.4 mm nozzle went back in on 2026-12-19. As of writing, no `PROBE_CALIBRATE` after that swap is recorded here, so 3.308 is the 0.3 nozzle's value.

History with the 0.4 mm nozzle: the owner's paper test on 2026-11-28 (bed at 60°C, nozzle at 150°C, bed centre) gave 3.249, and the owner then asked for 0.02 mm closer to the bed (3.269). On 2026-11-29, after a day of prints at 3.269, the owner judged the first layer a little high and asked for 5 to 8% closer: 0.013 mm, which is 6.5% of the 0.2 mm first layer. That gave 3.282; the owner asked for the same step again the same evening, giving 3.295. A larger number puts the nozzle closer to the bed. Each step is about twice the probe's repeatability, so one first layer may not show it.

The PID values and the Z offset live only in the `SAVE_CONFIG` block of the host's `printer.cfg`. For a rebuild, use the updated hotend PID below with the matching sensor curve, along with the bed PID and probe offset above. A saved `[bed_mesh default]` profile sits there too. Every print takes its own mesh.

**Hotend update, 2026-12-18.** Kevin now uses `ATC Semitec 104NT-4-R025H42G` per [Trianglelab's CHC V6 specification](https://www.trianglelab.net/products/chcceramic-heating-core-v6-hotend). The original cartridge variant remains unconfirmed. Both [Klipper curves](https://github.com/Klipper3d/klipper/blob/master/klippy/extras/temperature_sensors.cfg) specify 100 kΩ at 25°C. The nozzle read about 1.5°C below the bed with either curve before heating. A resistance that read 220°C with Generic 3950 reads about 206°C with the Semitec curve.

- Hotend PID at 220°C with full part cooling and the bed off was **Kp 13.092, Ki 1.479, Kd 28.967**. Saved and verified after restart. Bed PID and probe offset were unchanged.
- The previous setup paired `Generic 3950` and a 275°C limit with the 200°C PID in the bring-up table. Restore these together if reverting the change.

`SAVE_CONFIG` with the heaters on leaves Klipper in an error state ("Can not update MCU 'mcu' config as it is shutdown"): the board shuts itself down when the host stops talking to it mid-heat. A `RESTART` or `FIRMWARE_RESTART` clears it; nothing is lost.

Not done:

- **A print.**
- **The bed's tilt**, if it is wanted out mechanically: see "The bed's tilt". The mesh handles it as it is.
- Which physical end X and Y home to, by eye.


## Probing and bed mesh

Changed on 2026-11-28 after the owner asked for a faster bed scan and a mesh run stopped with "BLTouch failed to deploy".

- **`sample_retract_dist` 2.5 → 4.** The failure came on the fifth touch at the seventh mesh point, on the high side of the bed: with 2.5 mm of lift the pin did not always have room to drop again. Three full meshes at 4 mm (about 125 deployments) ran without one.
- **`samples` 5 → 2, `lift_speed` 20.** The probe repeats within 0.006 mm, so five touches per point bought nothing.

| Settings | Full 5×5 mesh, bed at 60°C |
|---|---|
| 5 samples, retract 2.5 (old) | about 215 s |
| 2 samples, retract 4, lift 20 mm/s | 92 s |
| 1 sample, retract 4, lift 20 mm/s | 56 s |

The largest difference at any point between a 2-sample and a 1-sample mesh was 0.015 mm; between two 2-sample meshes it was 0.018 mm. One sample is therefore as good as two by this measure; two is kept so a single bad touch is caught by `samples_tolerance`. A print normally meshes only the area it uses (`bedmeshtype` 1), which is quicker still.

The same three meshes put the bed's range at 0.28 to 0.29 mm, against 0.38 mm earlier in the day, still as a slope that is high on the right.

**Mesh fade, 2026-12-19 (printer-configs PR #12, pulled onto kevin the same day; takes effect at the next Klipper start):** `fade_start: 1`, `fade_end: 10`. Until then the mesh correction ran for the whole height of every print, so Z moved within each layer and the slicer's whole-step layer heights did not hold. With the fade, it tapers off between 1 and 10 mm. Above 10 mm, Z moves only at layer changes. The saved mesh spans 0.17 mm, so the taper is about 0.02 mm per mm of height.


### Z speed and probe speed

Measured later on 2026-11-28, each lift checked by probing the bed afterwards.

| Test | Result |
|---|---|
| 50 mm lifts at 40, 45 and 50 mm/s (400 mm/s²) | Position kept, within 0.005 mm |
| 56 mm lift at 60 mm/s | **Lost 28 mm on the first lift.** Z stalls somewhere between 50 and 60 mm/s. |
| 40 mm/s at 800 and 1500 mm/s², a 50 mm lift and five 4 mm hops each | Position kept, within 0.002 mm |
| Probe touch at 5, 10, 15, 20 mm/s, 10 touches each | Spread 0.005, 0.004, 0.007, 0.010 mm |

Set from that:

- `max_z_velocity` stays at **40 mm/s**. A Z stall leaves Klipper believing the nozzle is higher than it is, which is how a nozzle ends up in the bed, so the cap keeps its distance from the stall.
- `max_z_accel` 400 → **800**.
- Z homing's first approach 20 → **40 mm/s** (the second, measuring touch stays at 5), `z_hop_speed` 15 → **40**, BLTouch `lift_speed` 20 → **40**.
- BLTouch `speed` (the touch) 5 → **15 mm/s**.
- `homing_retract_dist` 2 → **4**, for the same reason as `sample_retract_dist`: room for the pin to drop again.

With these loaded: a full 5×5 mesh at 60°C takes **56 s** (87 s with the touch at 5 mm/s, about 215 s at the start of the day), and no point differs by more than 0.011 mm between the two touch speeds. Five Z homes in a row, each followed by a probe, agreed within 0.005 mm.

If a probe ever reports the bed far from where Klipper expects it, the nozzle is at probe height and Klipper's Z is wrong: correct it with `SET_KINEMATIC_POSITION Z=0` and lift before sending any other move.

### The bed's tilt

From the last mesh of 2026-11-28 (bed at 60°C), with a plane fitted to the 25 points:

- **Across X: 0.19 mm over the 140 mm probed**, reading higher on the right (0.13 mm per 100 mm).
- **Along Y: 0.10 mm over the 155 mm probed**, reading lower at the back.
- **With the tilt taken out the surface is flat within 0.07 mm** (0.02 mm rms).

So the plate itself is flat and sits slightly tilted to the motion. The mesh corrects this amount. Which way the X arm is cantilevered was not looked at; a free end that droops would read high in the same way.


### Bed mounts

The bed sits on three mounts in a triangle, adjusted with M4 screws (0.7 mm per turn). Their positions, read on 2026-11-28 with the owner holding the nozzle over each in turn:

| Mount | Nozzle over the mount | `[screws_tilt_adjust]` position (probe over the mount) |
|---|---|---|
| Left | X51, Y88 | 22, 102 |
| Right front | X126, Y51 | 97, 65 |
| Right back | X126, Y126 | 97, 140 |

- **`SCREWS_TILT_CALCULATE`** (after `G28`) probes over each mount and prints its height and how far to turn the two right-hand screws to match the left one. Its turn counts are clock-face minutes: `00:15` is a quarter turn.
- **Clockwise lowers the bed, counter-clockwise raises it**: the mounts compress as the screw tightens (per the owner). In Klipper's naming that is `CCW-M4`, which is what the config has, so the command's CW/CCW advice can be followed as printed.
- A mount height read straight off the probe can differ from the mesh's fitted plane by several hundredths of a millimetre, because the plate is not perfectly flat. The direct probe is the one to level by.
- `~/screws_check.py` on the host heats the bed to 60°C, takes a mesh, fits a plane and then runs `SCREWS_TILT_CALCULATE`, printing both.

The first run, with the owner part-way through adjusting: left +0.100 mm, right front +0.006 mm, right back -0.145 mm, so the right front needed raising by 0.09 mm (an eighth of a turn counter-clockwise) and the right back by 0.24 mm (a third of a turn counter-clockwise).

After the owner's adjustments the same afternoon (16:07): the three mounts within 0.03 mm of each other, mesh range 0.17 mm, tilt 0.07 mm across X and 0.03 mm along Y. What is left is the plate's own unevenness, about 0.10 mm, which no screw removes. One pass in between read 2.9 mm of tilt; the cause was not established and the next reading was back to normal, so treat a sudden large tilt as a seating problem before turning screws. The owner prefers tightening-only corrections: `SCREWS_TILT_CALCULATE DIRECTION=CW` gives them, using the lowest mount as the reference.

## Accelerometers and input shaper

Since 2026-12-18 both BTT ADXL345 V2.0 boards are connected to the Pi. **Keep both plugged in.** Klipper needs both at startup and a dropped USB link can stop a print. The assignments in `toolhead-kevin.cfg` select the correct sensor automatically for each sweep.

| Motion | MCU | USB serial | Sensor | Axis map |
|---|---|---|---|---|
| X, Z | `btt_adxl345` | `btt_acc` | `adxl345` | `y, -z, -x` |
| Y | `btt_adxl345_bed` | `btt_acc_bed` | `adxl345 bed` | `-z, y, x` |

**Saved on 2026-12-18** after rerunning all three axes with Stuart idle. The active settings are X EI 92.8 Hz, Y 2HUMP_EI 87.6 Hz and Z MZV 52.4 Hz. See the [calibration files and recovery settings](https://git.farh.net/farhoodliquor/printers/src/branch/master/docs/measurements/kevin/2026-12-18/calibration/README.md) and [shared-table measurements](https://git.farh.net/farhoodliquor/printers/src/branch/master/docs/measurements/kevin/2026-12-18/README.md). Keep other printers on the table idle during future calibrations.

**Before each print**, Kevin runs a [short mechanical check](https://git.farh.net/farhoodliquor/printers/src/branch/master/docs/kevin-mechanical-check.md) after homing. It records both sensors at rest and checks the X, Y and Z responses. Warnings go to the console and the monthly JSON log. They never pause a print or save new shapers.

**The toolhead board.**

- **As delivered it did not show on USB**: nothing at all on most attempts, once a device that failed to identify itself. Plugged in with its BOOT button held it appeared as the chip's boot drive, and with Klipper's firmware on it both cables tried work. So the cause was whatever firmware it came with, not a cable.
- **Firmware:** Klipper `v0.14.0-7`, built on the host for the RP2040 with no bootloader, USB, and the flash chip set to "GENERIC_03H with CLKDIV 4". That is what BTT's manual (revision of 2025-05-07) gives, and it is not Klipper's default. The USB serial number is set to `btt_acc`, the name BTT's sample config uses, so the device path names no chip id. Build settings are in `~/firmware-configs/config.accel` on the host and the output in `~/klipper/out-accel/`.
- **Flashing needs no sudo here:** `make KCONFIG_CONFIG=$HOME/firmware-configs/config.accel OUT=out-accel/ flash FLASH_DEVICE=2e8a:0003 NOSUDO=1` with the board in boot mode.
- **Pins** are from BTT's sample config (github.com/bigtreetech/ADXL345, commit `e2cfab0`).
- **Orientation:** `axes_map: y, -z, -x`. Measured from one X move and one Z lift: a push towards +X shows on the chip's Y, and one towards +Z on the chip's X, negative. The Y entry follows from those two; nothing on the toolhead moves in Y to check it.
- **Noise at rest:** 26 to 38 on each axis (Klipper's guide wants under 100).

**Baseline on 2026-12-06** at the bed centre, 20 mm up, cold

| Axis | Test | Peaks | Fits (frequency, vibration left, smoothing) |
|---|---|---|---|
| X | Klipper's defaults: 5–135 Hz, `accel_per_hz` 60 | 73.2 and 82.4 Hz, a small one at 119 Hz | `ei` 90.0 Hz, 0.0%, 0.042; `mzv` 74.6 Hz, 1.2%, 0.039; `zv` 85.6 Hz, 11.8%, 0.027 |
| Z | 5–100 Hz, `ACCEL_PER_HZ=7` | 30.5 Hz (largest), 45.8 and 88.5 Hz | `3hump_ei` 55.8 Hz, 3.2%, 0.290; `ei` 35.6 Hz, 5.7%, 0.260; `mzv` 27.2 Hz, 6.6%, 0.275 |
| Y (bed board) | Klipper's defaults | A broad one from 45 to 72 Hz, highest at 57 Hz; taller ones at 110 and 122 Hz | `2hump_ei` 85.4 Hz, 0.5%, 0.078; `3hump_ei` 97.4 Hz, 0.1%, 0.095; `mzv` 68.8 Hz, 7.0%, 0.044; `ei` 41.2 Hz, 8.9%, 0.194 |

- **December 6 X setting** `ei` at 90.0 Hz. It covers both X peaks, and its fitted acceleration ceiling (14700 mm/s²) is far above the 5000 limit.
- **December 6 Y setting** `2hump_ei` at 85.4 Hz, the fit Klipper recommends. It covers the broad low peak and the pair above 100 Hz; `mzv` leaves 7% behind. Its fitted acceleration ceiling is 7700 mm/s², still above the limit.
- Z shaping was disabled on December 6. The 5–100 Hz test uses `accel_per_hz_z: 7` by default since 2026-12-18. With the 50 mm/s² sweep component this stays under the 800 mm/s² Z limit. Keep that frequency ceiling with this setting.
- The 2026-12-06 table is the baseline record. The host's `~/resonance-2026-12-06/` contains the X spectrum and a truncated Y recording. No original Z recording was found.
- After a test Klipper leaves the toolhead up to about 20 mm from the test point: this version sweeps the toolhead slowly from side to side while it shakes.

**The bed board.**

- It came with BTT's own Klipper build (`v0.11.0-259`, 2023) and showed on USB straight away under the name `btt_acc`. This Klipper cannot use firmware that old: the first error is `Unknown spi_bus`.
- It now runs the same build as the toolhead board with the serial number `btt_acc_bed` (`~/firmware-configs/config.accel-bed`, `~/klipper/out-accel-bed/`), so the host can tell the two apart while both are plugged in. A board already running Klipper needs no BOOT button: `make … flash FLASH_DEVICE=/dev/serial/by-id/<its path> NOSUDO=1` with the Klipper service stopped.
- On 2026-12-18 gravity registered on positive chip X. A commanded Y move from 90 to 130 mm accelerated on positive chip Y and the return accelerated on negative chip Y. The map follows commanded travel. The remaining axis follows from the other two. The original Y sweep used a shared cable and different channel labels. Compare summed spectra, which are independent of axis order and sign.

## Slicer profiles

**Process profiles since 2026-12-19** (0.4 mm nozzle; the owner asked for exactly these six). All are named "@Kevin" and replace the "@V-Minion" set described below, which was removed (Ultra, Normal, Vase-Slow and the rest).

| | Standard | Faster | Fastest | Strong | Vase | TPU |
|---|---|---|---|---|---|---|
| Made from | Standard @V-Minion | Faster @V-Minion | Fastest @V-Minion | Standard | Standard + old Vase's spiral settings | TPU @Kevin 0.3 nozzle |
| Layer height, mm | 0.2 | 0.2 | 0.28 | 0.28 | 0.2 (first layer 0.28) | 0.2 |
| Walls | 3 | 3 | 3 | 4 | 1, spiral | 3 |
| Top / bottom layers | 3 / 3 | 3 / 3 | 3 / 3 (0.84 mm) | 4 / 4 (1.12 mm) | 0 / 4 | 5 / 3 |
| Lines, mm | 0.4 | 0.4 | 0.4 | 0.4 | 0.6 | 0.4 |
| Speed, acceleration | as the ladder table below | as below | as below | Standard's | outer wall 36 mm/s, 2000 mm/s² | walls 35/40 mm/s, 1000–1500 mm/s² |
| 30 mm cube, HTPLA (TPU: Inland), CLI estimate | 42m 32s | 41m 19s | 29m 47s | 32m 20s | 31m 02s | 1h 14m 37s |

- **Layer heights are whole full steps of Z** (the owner's requirement): a 0.9° motor (400 steps), 80:16 gearing and a 40 mm pulley move Z 8 mm per turn, 0.02 mm per full step. 0.2 mm is 10 steps and 0.28 mm is 14. 0.16, 0.24 and 0.32 mm would also put every layer at the same point of the motor's four-step drive cycle (0.08 mm), but the lines were seen at 0.16 as well (see Layer lines). `[bed_mesh]` has no `fade_end`, so mesh compensation moves Z within every layer of the print.
- Fastest and Strong use thicker layers (the owner). With 0.28 mm layers the filament's flow cap sets the wall speed: 12 mm³/s is about 107 mm/s on a 0.4 × 0.28 line. Fastest takes over from Ultra (0.3 mm).
- Strong follows the Mercury definition: Standard with a 4th wall, thick layers and 4 top and 4 bottom layers.
- The six "@Kevin 0.3 nozzle" profiles are kept but only offered while the printer preset's nozzle is 0.3.
- Checked by CLI slices only; none printed yet.

**History.** OrcaSlicer presets for this printer ("Kevin", with "@V-Minion" process and filament presets) were converted from the old SuperSlicer V-Minion set on 2026-11-28. The same day a family was added on top of the ladder results; each tier's speed and acceleration is a level the ladder actually ran:

| | Standard | Faster | Fastest | Ultra |
|---|---|---|---|---|
| Layer height | 0.2 | 0.2 | 0.2 | 0.3 |
| Walls / infill / travel, mm/s | 200 (outer wall 100) | 250 (outer wall 200) | 300 | 300 |
| Acceleration, mm/s² | 3000 | 4000 | 5000 | 5000 |
| Top surface and gap fill, mm/s | 60 | 100 | 150 | 150 |
| Bridges, mm/s | 40 | 50 | 60 | 60 |
| First layer, mm/s (1500 mm/s²) | 30 | 40 | 50 | 50 |

All four: 0.4 mm lines, 3 walls, 3 top and 3 bottom layers, 10% gyroid, 0.2 mm first layer.

Slicer estimates, ProtoPasta HTPLA profile (225°C, 17 mm³/s, 15 s minimum layer time):

| Part | Normal (old) | Standard | Faster | Fastest | Ultra |
|---|---|---|---|---|---|
| 30 mm Orca cube | 54m 07s | 47m 46s | 45m 36s | 44m 24s | 30m 55s |
| Thin-walled drawer, 54 × 74 × 39 mm | 2h 00m | 1h 10m | 1h 06m | 1h 03m | 45m 01s |

- **The three 0.2 mm tiers end up close together** because two other things set the pace: the filament's 15 s minimum layer time (the cube has 150 layers, so 37 minutes of it is that floor) and the hotend's melt rate, which caps a 0.2 × 0.4 mm line at about 240 mm/s for this filament and 170 mm/s for the 12 mm³/s silk PLA.
- The printer preset's limits were raised to 300 mm/s and 5000 mm/s² to let these through. The older profiles (Normal, Fast and so on) ask for 2000 to 3000 mm/s² and now get it, where the old 1500 limit used to hold them back.
- None of the four had been printed when this was written.

**Polymaker PolyLite PLA Pro, 2026-12-18:** "PLA-Pro (Polymaker PolyLite) @Kevin", made from the PLA-HT preset. It runs at 220°C with the bed at 60°C and has density 1.23, within Polymaker's data sheet (V5.6: nozzle 190–230°C, bed 30–60°C). The flow ratio (0.97), flow cap (12 mm³/s), pressure advance (0.062), full fan and 15 s minimum layer time are PLA-HT's, not measured on this filament. Not yet printed.
- **Max flow test, 2026-12-19 (0.4 mm nozzle, 220°C with the Semitec curve):** Orca's test (0.7 × 0.32 mm line, flow ratio 0.97) ramps 0.5 mm³/s per mm from 5 mm³/s. The owner saw visibly bad extrusion from about 17 mm, where the G-code runs 13.5 mm³/s (69 mm/s). The preset's 12 mm³/s cap is about 11% under that.

### Flexibles, 2026-12-17

From 2026-12-17 kevin mostly prints flexibles, fed from dryer boxes, with the 0.3 mm nozzle kept for now (the owner). The 0.4 mm went back in on 2026-12-19.

- **Back on the 0.4 mm nozzle, 2026-12-19:** the Kevin printer preset is 0.4 again (layer limit 0.32) and opens with the "@Kevin" process profiles (table above). The "@Kevin 0.3 nozzle" profiles are kept but only offered while the printer preset's nozzle is 0.3 (`compatible_printers_condition`). "TPU @Kevin" is the TPU process for the 0.4: the 0.3 TPU process with 0.4 mm lines, 0.2 mm layers, 3 walls and 5 top and 3 bottom layers. At that line the filament caps set the wall speed: about 31 mm/s for Inland TPU, 12.5 mm/s for NinjaFlex. Both TPU filaments are offered with either TPU process. The PLA-HT preset's pressure advance (0.062) was last changed on 2026-12-05, after the 0.3 went in, so it may be a 0.3 value. CLI slices checked the presets; nothing printed yet.
- **Orca presets:** "TPU @Kevin 0.3 nozzle" (process) with "TPU (Inland) @Kevin" (95A: 220°C, bed 50°C, 2.5 mm³/s) or "TPU-NinjaFlex (NinjaTek) @Kevin" (85A: 240°C, bed 40°C, 1 mm³/s, from NinjaTek's guidelines; its earlier values were copied from a PETG preset). Both keep the part fan low, because kevin's fans are strong (the owner): 15–35% for Inland, 15–30% for NinjaFlex, overhangs 60% and 50%. Both are offered only with the TPU process. The process runs walls at 35/40 mm/s, top surfaces at 20, accelerations at 1000–1500 mm/s², with 20% gyroid and 7 top layers, and retracts only when a travel crosses a wall. The filament presets switch the filament sensor off for the print and the Kevin printer preset limits the prime line to the filament's flow cap.
- **First TPU print:** an Orca cube in Inland TPU, sliced with Faster before the TPU process existed. It finished, with a bubbly, poorly covered top, strings and dotted bands on the walls; the spool was wet enough to fog the dryer. Not yet reprinted with the TPU process and a dried spool.
- **First NinjaFlex print:** an Orca cube, also sliced with Faster by mistake (the filament preset applied: 230°C, 30–70% fan). Bad layer adhesion, stringing and a poor surface (the owner). The preset then went to 240°C with the lower fan; the spool is probably wet as well.
- **Load and unload are slowed for TPU and purge more** in `printer-kevin.cfg`: 250°C (the owner: hot enough for whatever was in the hotend; NinjaFlex melts at 216°C), 60 mm/min (2.4 mm³/s) for the push through the nozzle and a further 60 mm purge, 600 mm/min to feed to the hotend and 1500 mm/min for the first unload pull. Before 2026-12-17 a load heated to 185°C and pushed 12 mm³/s, which would buckle TPU, and its 15 mm purge left TPU in the hotend when PLA went in. During a pause (`M600`) the hotend goes back to the print's own temperature after a load or unload. Once the hotend is hot, a load takes about 2 minutes; PLA loads the same way.

### Layer lines, open since 2026-12-17

The owner sees a fine pattern of lines on the walls, "almost like every other line", on the 0.3 mm nozzle and earlier on the 0.4 mm one. Not bands at 8 mm. Cause not found. What was measured:

- **Layer height:** the same pattern at 0.2 mm (0.4 nozzle), 0.15 mm and 0.16 mm. 0.16 mm is a whole number of the Z motor's 4-step drive cycles (0.08 mm), so the motor's microstep position is not the cause.
- **Slicer:** in the plain 0.16 mm cube every layer is the same (15.1 s, walls 47-53 mm/s, same seam, fan 100%), and a vase-mode cube (Faster, spiral, 10 mm/s, 0.42 mm³/s, 11.9 s per turn, every turn identical) still shows the lines.
- **Temperature:** over the 42-minute vase print the hotend held 220°C within ±0.25°C (standard deviation) and the bed 70°C within ±0.1°C, read from Klipper's per-second log.
- **Motor current:** the plain 0.16 mm cube was printed at 0.6 A and again at 0.8 A (layers 167-173 of the second ran at 0.7 A). Compared by the owner: not yet recorded. The vase pair below ran at 0.8 A and still has the lines.
- **Vase pair, 2026-12-18** (`Codex-Kevin-HTPLA-VasePair-016`, the owner's test, 56 minutes): two spiral-vase boxes, printed one after the other.
  - Box 1: 30 x 30 x 18 mm, at the front of the bed, walls at 10 mm/s.
  - Box 2: 30 x 60 x 18 mm, long side along Y, walls at 15 mm/s.
  - Both: 0.16 mm, PLA-HT at 220°C, fan 100%, wall acceleration 1000 mm/s², motors at 0.8 A. Each turn takes 11.9 s, and every turn after the bottom has the same speed and flow.
  - Hotend: standard deviation 0.24°C (218.6 to 221.2°C). Bed: 70°C ±0.2. No retransmits on either MCU link.
  - The owner's photos show the lines on both boxes, on the 30 mm walls and on the 60 mm face along Y: a fine, even texture, with single lines standing out at irregular spacing.

- **CHC V6 comparison, 2026-12-18.** Repeated the same 30 × 30 × 60 mm Stone Grey Marble HTPLA spiral tower after the sensor curve change and PID tune above. Both runs completed 375 layers at 0.16 mm, 15 mm/s below 30 mm and 10 mm/s above, with 220°C requested at the nozzle and 70°C at the bed. The new run took 70 minutes and paused at layer 211 after a filament sensor dropout. Exclude the restart near 33.6 mm from surface comparisons.
  - The nozzle readings averaged within 0.01°C of 220°C for each half of both towers. Standard deviations for the lower and upper walls were 0.13 and 0.14°C before, 0.16 and 0.15°C after (sampled layers 8–185 and 191–372, excluding 208–215). The curve change raised the effective print temperature. The readings give no evidence of tighter temperature control.
  - The owner reported initial extrusion difficulty. The sharp horizontal line in the four photos matches the pause at 33.63 mm, about 3.6 mm above the speed change. Klipper recorded about 23 seconds paused. Part cooling was commanded to 100% at the pause and on resumption. The owner tore the tower by hand and it split mainly along this line. That identifies a weak restart joint and leaves the strength of uninterrupted layers unresolved.
  - Finer lines remain above and below the pause. Two views show bands near 40, 47 and 54 mm. That spacing is inconsistent across faces and heights. The photos alone do not establish a repeating Z error or a change in overall banding.


## Host

Set up on 2026-11-28 on a blank MainsailOS image. The old host and its `printer.cfg` are gone. Rebuilt on 2026-12-17 on a microSD card after the USB boot drive failed; see "Rebuild, 2026-12-17" below.

| | |
|---|---|
| Computer | Raspberry Pi 4 Model B (the plan had been a Pi Zero 2), booting since 2026-12-17 from a 64 GB microSD card (SanDisk) in the Pi's own slot; before that from a USB flash drive, which failed |
| System | MainsailOS, Debian 13, 64-bit |
| Klipper | Mainline Klipper `v0.14.0-7-ge6c3e65fd` since 2026-11-29, updated through Moonraker's update manager from the image's `v0.13.0-642-g77d5d942e`. The mainboard still runs the `v0.13.0-642` firmware; Klipper starts with it and reports no warnings. The host MCU was rebuilt at `v0.14.0-7` on 2026-12-17. The Mercury machines run Kalico; this one does not. |
| Moonraker | `v0.10.0-19-g1ed102e` |
| Plugin | `led_effect` (checkout `266f104`, 2026-03-16) linked into `klippy/extras/`, with a line in Klipper's `.git/info/exclude` so the tree does not show as modified |

What the image needed:

1. **Host MCU**, for the filament sensor pins. Built with a config holding only `CONFIG_MACH_LINUX=y`, copied to `/usr/local/bin/klipper_mcu`, `scripts/klipper-mcu.service` installed and enabled, login user added to the `tty` group. This is the only step that used `sudo`, which asks for the account password on this image.
2. **`led_effect`**, cloned and linked by hand as above.
3. **Both config repositories** in `~/printer_data/config/`.
4. **`printer.cfg`** as described under "Config files".
5. **`moonraker.conf`**: one added line including this printer's file from the Moonraker config repository (power relay on GPIO27, job queue). The original is kept beside it as `moonraker.conf.pre-kevin-2026-11-28`.
6. **Mainboard firmware**, built but not flashed: STM32G0B1, 8 KiB bootloader, 8 MHz crystal, serial on USART2 (PA3/PA2) at 250000 baud. The image is in the config folder as `firmware/firmware.bin`, where Mainsail can download it.

The image already had the serial port ready (`enable_uart=1`, Bluetooth overlay disabled, no serial console), so none of the Pi-side changes listed under "Raspberry Pi link" were needed. The firmware build configs are in `~/firmware-configs/` (`config.rpi`, `config.mainboard`) and the builds in `~/klipper/out-rpi/` and `~/klipper/out-mainboard/`.

### Screen and KlipperScreen, 2026-12-24

The Waveshare 4.3" DSI screen (800×480) shows a picture with `display_auto_detect=1` alone, which sets it up as Raspberry Pi's official 7" display, but **touch does not work that way**, nor with `vc4-kms-dsi-waveshare-800x480`: the kernel's `edt_ft5x06` driver registers "generic ft5x06 (00)", its ID registers return I/O errors and it never reports a touch. This is raspberrypi/linux issue #6298; a maintainer suspects the panel has another touch controller behind a microcontroller that only partly imitates the FT5x06. What works (2026-12-24, set by the owner with `sudo`; backup `config.txt.pre-waveshare`): `display_auto_detect=0` and, at the end of `config.txt`,
```
dtoverlay=vc4-kms-dsi-waveshare-800x480,disable_touch
dtoverlay=rpi-ft5406
```
The legacy `rpi-ft5406` driver registers `raspberrypi-ts`; taps land where they are made, with no inversion needed. The reporter of #6298 found it conflicts with ribbon-cable Pi cameras. The kernel still logs `failed to enable backlight: -5` at boot, but the backlight (`/sys/class/backlight/10-0045`) is on at 255. Fitting the screen rebooted the Pi.

KlipperScreen v0.4.8-67 is installed with X11 as a service (the installer needs `sudo`, so the owner ran it: `SERVICE=Y BACKEND=X ~/KlipperScreen/scripts/KlipperScreen-install.sh`); the Pi now boots to a console. Moonraker's update manager tracks it (printer-configs #29). Its config is `~/printer_data/config/KlipperScreen.conf`: theme `kevin`, confirm e-stop, macros on the side button, MCU and Pi temperatures in the title bar, gentle extrude speeds for TPU, and preheats PLA 230/65, PETG 240/70 (the owner: 70, not the preset's 80), TPU 220/50 and NinjaFlex 240/40. **KlipperScreen rejects comments at the end of a line** (an error dialog at start-up); put them on their own line.

The `kevin` theme (`~/KlipperScreen/styles/kevin`, excluded from git through `.git/info/exclude` so the update manager stays clean) is z-bolt recoloured black and yellow, with the Squirrelbrain logo on the start-up screen and a faint RatRig rat in the background. The logos are third-party marks for personal use, so the theme stays on the host and out of these repositories. A screenshot can be taken over X: `DISPLAY=:0` and `Gdk.pixbuf_get_from_window` in `~/.KlipperScreen-env/bin/python`.

### Moonraker v0.11 Host header check, 2026-12-24

The owner's "update all" in Mainsail moved Moonraker from a December build to v0.11.0-28, and the web UI then could not connect: every request from the owner's computer got "Unauthorized", although its address is inside `trusted_clients`. Moonraker v0.11 added a default Host header check for trusted clients: the name the browser uses must be localhost, end in `.local` or `.internal`, or appear in `cors_domains` or `trusted_clients`. kevin is reached by a name under the house's own DNS domain, which is none of those. Fix: the printer's hostname, with and without `:7125`, added to `cors_domains` in the host's own `moonraker.conf` (not in this repo, which is public; backup `moonraker.conf.pre-hostcheck-2026-12-24`). Moonraker updated first and restarted, so the rest of "update all" did not run: Klipper (v0.14.0-7 → -17) and Mainsail (v2.19.0 → v2.20.0) were still pending afterwards. bob will need the same entry when its Moonraker reaches v0.11.

A Klipper host update can now be followed by a board flash without a power cycle (`~/firmware-configs/flash-skr2.sh`, see "SKR 2 firmware and host link").

### Rebuild, 2026-12-17

The USB flash drive the host booted from dropped out twice during prints on 2026-12-07 (read errors on the G-code file, the print stopped, the drive came back after a power cycle). The host was rebuilt on a new MainsailOS image (3.0.2, Debian 13) on a 64 GB microSD card in the Pi's own slot, with the same Klipper commit, so the mainboard firmware did not need flashing. The card does not answer SanDisk's health query (CMD56), so it gives no warning of wear. Kernel `mmc0` errors and the root filesystem's error count are the only early signs.

Restored from a copy of the old host taken on 2026-12-14:

- Config folder, G-code files, Moonraker's database (print history and Mainsail's settings, through Moonraker's own restore: put the file in `~/printer_data/backup/database/` and call `/server/database/restore`), and the firmware build configs.
- `led_effect` at `266f104`, linked as before. The `out-*` build folders are listed in Klipper's `.git/info/exclude` as well.
- Host MCU built from `config.rpi` at `v0.14.0-7`, installed with its service. **The login user had to be added to the `tty` group again** (step 1 above): without it Klipper stops at startup with `Permission denied` on the host MCU's port.
- Obico plugin at the same checkout, with its own Python environment and service; its config came back with the folder, so the printer did not need linking again.
- The system journal and the printer logs in memory again (`Storage=volatile`; a 200 MB tmpfs on the logs folder), so logs are lost at every reboot.
- The private hourly backup, with a new deploy key.
- `printer-configs` now cloned from git.farh.net; the separate Moonraker config repository is folded into it as `moonraker/`.

The image's Crowsnest fails at every boot because there is no camera; that is harmless.

State at the end of 2026-11-28:

- **The config loads offline** against the firmware built above (Klipper's batch mode, the method in `thebrain.md`): every pin in the converted config exists on this board's processor and no option is rejected by mainline Klipper. That says nothing about whether the wires are on those pins.
- **The board is an SKR Mini E3 V3.0, and it came with Marlin on it.** Its boot message on the serial link, read at 115200 baud while the relay was switched on: `Marlin bugfix-2.0.x`, author `BigTreeTech, SKR-mini-E3-V3.0`, compiled 2022-10-11.
- **Klipper was flashed from an SD card the same day.** `firmware.bin` was copied to the FAT partition of a card that also held another system's second partition; the bootloader took it as it was. Afterwards the Marlin message was gone and the board sent Klipper's periodic `stats` messages at 250000 baud, which decode with a valid checksum against the dictionary of the build above. `scripts/flash-sdcard.sh` could not be used because no Klipper build was answering.
- **Klipper host update, 2026-11-29: `v0.13.0-642` to `v0.14.0-7`**, 195 commits, done with the printer idle and its relay off. The config needed no changes: the three entries added to Klipper's `Config_Changes.md` in that range are a corrected `PID_CALIBRATE` calculation (stored values stay valid), a removed `TEMPERATURE_PROBE_CALIBRATE` parameter this printer does not use, and an internal change to `probe:z_virtual_endstop`. The update also moved `greenlet` and `cffi` in the Python environment. Neither firmware was rebuilt: the mainboard needs the SD card (or `scripts/flash-sdcard.sh` with a card left in the board) and the host MCU needs `sudo`. The version string ends in `-dirty` because of the `led_effect` plugin's link in `klippy/extras`; it did before the update too. Not yet printed on.
- **Moonraker's own update entry can show as invalid with version `?`.** Seen 2026-11-29: its last check had failed to reach GitHub, and Moonraker then lists the entry with no version at all. A refresh of that one entry fixed it. The entry also carries a standing note about an untracked `timelapse.py`: a link left by the image's timelapse plugin, which is installed but switched off in `moonraker.conf`. It does not block updates.
- **Klipper connected at the end of 2026-11-28** (`v0.13.0-642-g77d5d942e` on the mainboard and the host MCU), after three rounds on the two link wires. What went wrong, in order: no link wires at all; the board's transmit reaching the Pi but nothing arriving at the board (neither Marlin nor Klipper reacted to anything sent, while the Pi's own pin 8 was seen going low during a serial break); then the two wires swapped. Two checks that settled it from the host: with a pull-down on the Pi's receive pin, a missing wire reads low and a live board reads high; and fast-sampling the Pi's pins through `/dev/gpiomem` with pin 8 set as an input showed the board's 4 µs bits arriving on the wrong pin.
- **First readings with nothing heated or moved:**
  - Hotend thermistor 21°C. All four TMC2209 drivers accepted their settings over UART. Probe reads open with the pin stowed. Unload button reads released.
  - **Bed thermistor read about -80°C and drifted** at first, which is an open input. The owner fixed the connection and it then read 21°C, matching the hotend. The config's `min_temp: -130` for the bed hid the fault from Klipper. It is now 0, the same as the hotend's, so an open bed thermistor stops Klipper at start-up.
  - **X and Y endstops read TRIGGERED at rest.** These are the drivers' stall signals on `PC0` and `PC1`. Triggered while idle most likely means the X-DIAG and Y-DIAG jumpers are not fitted, leaving the pins pulled high. Homing must not be tried until both read open at rest: with `homing_retract_dist: 0` a triggered pin would be accepted as "home" wherever the axis happens to be.
  - Filament sensor reads "filament present" (GPIO6 low), and the owner confirmed filament was in it.
- **The power relay works** from Moonraker on GPIO27 and is left off. With `klipper` bound to the relay in Moonraker, the Klipper service stays stopped while the printer is off.
- **The host had no route to the internet during the install.** Every outbound connection timed out, so the repositories and the plugin were copied over from another computer. The owner opened it up later the same day; `git fetch` from GitHub and the package mirrors answer now.
- The camera service fails to start; no camera has been set up.

### Obico, 2026-11-29

The owner installed the Obico plugin for Klipper (`moonraker-obico`, v2.2.8) with its own installer and linked it to their self-hosted Obico server.

What the installer put on the host:

- The plugin in `~/moonraker-obico` with its own Python environment beside it, and a `moonraker-obico` system service.
- `moonraker-obico.cfg` in the config folder. It holds the link token for the server, so it stays on the host and out of this repository.
- `[include moonraker-obico-update.cfg]` at the end of `moonraker.conf` (an update-manager entry for the plugin) and `[include moonraker_obico_macros.cfg]` in `printer.cfg`, the latter a link into the plugin's folder. The macros are for layer-change reporting and re-linking.

What it took to load them:

- Klipper had restarted after the install and already had the macros.
- Moonraker needed a restart to see the update entry and to manage the service. **A Moonraker restart switches the printer off:** the relay's `initial_state` is off, and Klipper stops with it. It was switched back on straight away because the nozzle was still at 90°C and the heatbreak fan stops with the power.
- After that Moonraker lists `moonraker-obico` among its services and its update entry is valid.

State afterwards:

- The plugin reaches the server over HTTP and is linked (the server returns the printer's record).
- **Its live connection to the server did not stay up at first.** The server accepted the connection, sent its first message, and closed it about half a second later with WebSocket code 1011 (an internal error on the server's side). A test connection from the host that sent nothing at all was closed the same way, so the cause was on the server. The owner fixed the server the same morning; since 10:27 the connection has held.
- **Never open a second connection with the printer's link token.** A repeat of that test, made after the server was fixed, was a second connection on the same token. The server closed both with code 4321, and the plugin logs "Shared auth_token detected. Shutting down" and stops reconnecting until its service is restarted. To check the connection, read `moonraker-obico.log` instead.
- With no camera, the plugin logs a failed snapshot every couple of seconds and its video stream does not start. Failure detection needs a camera.

### Filament button, 2026-11-30

The owner wanted the filament sensor's button to switch the printer on, and only the button, not the filament-insert switch. Klipper cannot do that: it is stopped while the relay is off. So the button moved from Klipper's `[gcode_button filament_unload]` to a `[button filament_unload]` section in this printer's Moonraker file, which is read all the time.

- **Printer off:** a press switches the relay on and Klipper starts. The owner pressed it on 2026-11-30: relay on, Klipper ready about five seconds later.
- **Printer on and Klipper ready:** a press runs `UNLOAD_FILAMENT`, as before. Not yet pressed since the move. From off it therefore takes two presses to unload, the second once Klipper is up; a press in between does nothing.
- The filament-insert switch (GPIO6) is still Klipper's and cannot switch anything on.
- **Only one program can hold a pin.** Klipper's config must not name GPIO5 again while Moonraker has it, or Moonraker's button fails to load. The host MCU service keeps a pin claimed after Klipper stops, so when moving a pin from Klipper to Moonraker, restart Klipper with the new config (`FIRMWARE_RESTART`) before restarting Moonraker. `gpioinfo` on the host shows who holds each line.
- **Restarting Moonraker switches the printer off** (`initial_state: off` on the relay). Do it between prints, with the hotend cool.
- Moonraker's log does not record what asked for a power-on, so a press cannot be told from a click in Mainsail afterwards.

### Holding the button: filament sensor off, and cooldown, 2026-12-03

Written and loaded on 2026-12-03 at the owner's request. Both macros were run from the console with the printer idle and cold, reading the strip's colour data and the sensor state back: the sensor went off and on, the blue end LEDs came back within 3 s of every effect being stopped, and `COOLDOWN` switched the printer off 30 s later. The button itself has not been pressed since, and nobody has yet looked at the colours on the strip.

- **With the printer on, how long the button is held decides what it does:** under 1 s unloads, 2 to 5 s switches the filament sensor off or back on (`TOGGLE_FILAMENT_SENSOR`), and 5 s or more starts the cooldown (`COOLDOWN`). Both macros can also be typed in the console. A hold between 1 and 2 s does nothing, so letting go early does not start an unload. Moonraker measures the hold when the button is released, so nothing happens while it is still held. With the printer off, any press or hold only switches it on.
- **Cooldown is the idle timeout's shutdown, started by hand:** motors and heaters off, part fan on full, and the printer switches itself off once the hotend and bed are both below 50°C. The strip flashes white once. It is refused during a print or a pause. Heating something again cancels the power-off, as it does after the idle timeout.
- **Sensor off means both halves:** no pause on runout and no `LOAD_FILAMENT` when filament is pushed in. Klipper switches the sensor on again at every start, so "off" lasts until the next restart or power-off.
- **The LED strip shows the state.** Going off: three blue blinks, then the two end LEDs (1 and 14) stay blue for as long as the sensor is off. Going on: one green flash and the blue goes out. The sensor's own light cannot be used: it follows the sensor's switches and has no input from the printer (designer's page, read 2026-12-03; the schematic was not read).
- The LED plugin adds effects that run together (read in its source at the installed checkout), so the blue sits on top of the state colour: on a yellow strip the end LEDs look pale blue, not pure blue. The shared macros stop every effect at each state change, so a timer puts the blue back every 3 s while the sensor is off; it can be missing for up to 3 s after a state change.
- **After a start the strip breathes yellow** (`printer_idle`), set by `STARTUP_IDLE` since 2026-12-17. Before that nothing set an effect after a start (`startupinit` is False), so the strip sat in its plain configured yellow. An effect that stops leaves its LEDs dark. Found on the printer on 2026-12-03: the first version left the strip dark after a flash. When a flash ends with no state effect running, the strip's configured colour is now put back with `SET_LED`. That is done once per flash, not on the 3 s repeat, because `SET_LED` counts as activity for the idle timeout.
- While `UNLOAD_FILAMENT` is running, Moonraker is waiting on it and handles further presses only afterwards.

## Behaviour inherited from shared files

- `startupinit` is False since 2026-11-28, as on thebrain: a Klipper start does not heat, home or sweep the bed. `warmonboot: 1` only takes effect if it is turned back on. Since 2026-12-17 `STARTUP_IDLE` (copied from thebrain) sets the idle LED effect after a start and dwells for 1 ms, which starts the idle timer: a printer switched on and never used powered itself off after 10 minutes. Without the relay (2026-12-24) the idle timeout only turns the motors and heaters off.
- `_CLIENT_VARIABLE` (added 2026-11-28) points Mainsail's `PAUSE`, `RESUME` and `CANCEL_PRINT` at the shared `_PAUSE_HOOK`, `_RESUME_HOOK` and `_CANCEL_HOOK`: LED state changes, a 1 mm retract on pause and 5 mm on cancel, park with a 5 mm lift, and the cool-down check after a cancel (a power-off countdown until the relay went on 2026-12-24). Pause, resume and cancel are not yet exercised on this printer.
- **The park lift is 5 mm here, not thebrain's 15.** `PRINT_END` first lifts Z to 95% of its travel (171 of 180 mm) and then parks. With a 15 mm lift the park height was clamped to exactly 180, and the move across to the park corner was rejected (`Move out of range: 175 180 180`) because the bed mesh adds a few microns there. That ended the first print after the change in an error on 2026-11-28, with the part fan left on. A print that itself ends above about 175 mm would still hit this; the mesh has no fade configured.
- **Prime line on** since 2026-11-28 (`wipeline` 1, set in `_Printer_Variables` only and copied into the saved variables at boot, as on the Mercury machines). `PRINT_START` draws it 5 mm to the left of the print's first-layer bounds, which the slicer passes as `SIZE` (measured on a sliced file: the bounds include the skirt). The first version, one thin 60 mm line carrying 4.5 mm of filament, was judged far less effective than the Bambu A1 mini's purge line by the owner on 2026-11-29. Since then `WIPE_LINE` follows the A1 mini's start G-code: 20 mm of fat line carrying 10 mm of filament at 6 mm³/s, 25 mm of thin line, and a fast 5 mm move at half height to break the strand. 50 mm in all. Rendered for several print positions, not yet printed.
- **Print start follows the A1 mini where this printer can** (2026-11-29, the owner's direction: copy Bambu behaviour when it is sensible and supportable). Read from the A1 mini's start G-code: it homes and levels with the nozzle at 140–170°C, pulls back only 1 mm, and reaches print temperature parked over its purge chute just before the purge line. kevin used to probe 10°C short of print temperature with 10 mm pulled back. With `probe_temp: 150` in `_Printer_Variables`, `PRINT_START` now homes and meshes at 150°C (a nozzle still hot from the last print gets 1 mm pulled back and is left to cool to 170°C first), then `WIPE_LINE` heats to print temperature 5 mm above the start of the line, pushes 1.2 mm back and draws the line. Not copied: the flush of about 100 mm of filament and the wipe on a pad (no chute or wiper here), the flow calibration lines (Kevin gained a separate vibration check on 2026-12-18), and the wipe down to the bed surface (stops at 0.15 mm). Cost: the heat-up from 150°C now comes at the end of the start sequence. On the first run (2026-11-29, from a warm nozzle, bed from 21°C to 65°C, 225°C print temperature) the start took about 3.5 minutes to reach the line, of which the last heat-up was roughly 40 s. That first run stopped at the line: Klipper refused the fat stretch ("Move exceeds maximum extrusion (1.203mm^2 vs 0.640mm^2)") and the print was cancelled before any line was drawn. The template rendering done beforehand cannot catch a limit Klipper applies to the finished move. Fixed with `max_extrude_cross_section: 2.0` on kevin's extruder; `WIPE_LINE` now also reads that limit and pushes less filament where it is lower. The line itself has still not been printed. **The wait at the line was mostly the nozzle settling, not heating** (measured on a print on 2026-11-30, 150°C to 220°C): 25 s to reach 220°C, then 40 s more while it overshot to 225°C and drifted back, because `M109` only returns once the temperature is within 1°C of the target and steady. The owner asked why the nozzle sat over the bed for so long. `WIPE_LINE` now sets the target and goes as soon as the nozzle is within 2°C below it, so the line may be drawn a few degrees hot.
- No `[firmware_retraction]` section since 2026-11-28: the slicer presets retract themselves (0.5 mm), and Mainsail's pause and cancel use their own retract. `G10`/`G11` are therefore not available.
- **A filament runout pauses the print only if the sensor still reads empty 2 s later** (since 2026-11-28). The switch gives false "no filament" readings when the toolhead is thrown around: four during the X/Y speed ladder, one during a mesh and one that paused a real print, against a line that was dead steady for 20 s at rest and through a 26-minute print capped at 1500 mm/s². Measured on the Pi's pin during a 24-minute print at 4000 mm/s² (Faster profile): four false readings, lasting 0.002, 0.007, 0.008 and 0.26 s. Klipper saw three runout events from them, the confirmation ignored all three, and the print finished. So 2 s leaves a wide margin over the longest one seen. Each ignored reading prints a line in the console. A real runout is seen 2 s later than before, which at this hotend's top flow is about 14 mm of filament. **On 2026-12-17 one lasted past the 2 s check and paused a print** (the 0.16 mm cube at 0.8 A, layer about 178 of 187): four false readings that print, the first at about layer 80 and the rest near the top.
- The shared idle timeout's paused branch sets Mainsail's `idle_state` variable on `RESUME`. That needs a reasonably current `mainsail.cfg` on the host. Unverified here.
- `Z position_min` is -1 (was -5 until 2026-11-28). With the probe offset calibrated, Z0 is the bed surface, so this number is how far a probing or printing move could push the nozzle into the bed if something goes wrong; the mounts compress by more than that. It has to stay below zero because the mesh and small offset tweaks take the first layer slightly negative in places. It does not limit Z homing itself, which runs until the probe triggers; Klipper's BLTouch check before each deployment is what guards that.

## To check when someone is at the machine

- That nothing depended on the old bed `min_temp` of -130: with 0, a room below freezing stops Klipper, as the hotend's limit of 0 already did.
- The supply voltage (the fans run on it and work, so they match).
- That the shared macros behave on mainline Klipper: they were last exercised on Kalico.
- That pause, resume and cancel behave after the 2026-11-22 macro change.
- That the filament button still unloads with the printer on, now that Moonraker reads it (2026-11-30).
- Check USB reliability through a full print with both boards connected. Inspect `bytes_retransmit` and `bytes_invalid` for both accelerometer MCUs in `klippy.log`.
- The filament button's holds, by hand: 2 to 5 s switches the sensor off and on, 5 s or more starts the cooldown, and a short press still unloads. Also whether the blue end LEDs can be told apart from the strip's state colours (2026-12-03).
