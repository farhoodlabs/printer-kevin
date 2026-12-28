# Front electronics case

> [!CAUTION]
> **PRINT HOLD — ALL PARTS. DO NOT PRINT.** Treat every design and variant as suspect.
> Extensive printability and hands-on assembly validation are outstanding. This overrides all
> earlier print advice, CAD checks, slicer results and reports of a part being fitted.
> [Individual holds and required tests](../README.md)

A second case in Squirrelbrain's style, for the corner in **front** of the V-Minion's cross piece. It holds the
Raspberry Pi 4, right side up on four fixed posts. The SKR 2 stays in the rear case.
It has a 5 V exhaust fan in the lid, and its front is the screen. Drawn 2026-12-25, front redrawn 2026-12-26.

**[Print history](../README.md#case-print-history), 2026-12-28.** The owner has printed the bottom
with the wider Pi feet and the lid with recessed fan nuts. Fit on the reamed Pi and lid
removal past the screen plate remain unverified.
The M3 screw and nut failures were on an earlier base of unknown revision.

**Front bottom [#62](https://git.farh.net/farhoodlabs/printer-kevin/issues/62).**
The earlier slice started circular walls over seven open slots. The four Pi mounts and
three lid mounts now use the nut seat from the [rear split post](../rear-case/#lid-nut-seats-in-the-rear-bottom).
The owner confirmed nut fit in that printed sample. All seven front pockets have a flat
floor and stop, two 0.20 mm bridge steps, and a 6.7 mm opening. The straight entry extends
3.1 mm farther on the widened Pi feet and 1.1 mm farther on the lid blocks than on the sample.
The four tilted screen mounts keep their original hex nuts. Full assembly remains unverified.

![Current SolidCraft front base with four Pi mounts and a flat floor along the cross piece](preview-front-base.png)

Kevin uses manual power. The four relay posts, their nuts and their blind holes were removed on 2026-12-27.
The [4010 exhaust mount](#lid-exhaust) now matches the rear lid. The cable entry is unchanged.
Earlier assembly images show the previous base and countersunk fan screws.
The planned 24 V input feeds a 24 V to 5 V buck converter inside this case. Only the 5 V output
feeds the Pi. Converter placement, fit and mounting are deferred.

Until the evening of 2026-12-25 the Pi sat upside down on Squirrelbrain's `Pi4_MOUNT`, in an opening in the front
wall. The owner dropped the mount: none of the Pi's ports has to reach an outside face, since all its cabling is
inside the case. In this mirrored corner the mount could only go in upside down, which needed an air intake cut
into the floor, and its opening left the lid 0.65 mm thick beside the corner bevels. That version is in this
repository's history.

Until 2026-12-26 the case had a plain front wall and the screen stood in front of it: on two brackets, on an arm
from the Y idler, and last on a console 55 mm deep, 44 mm past the idler (the owner: "hanging way off the front
like that is gross"). Those are in the history too. Now the case has no front wall and the screen closes it.

| File | What it is |
|---|---|
| **HOLD** `kevin-front-case-bottom.sc` | SolidCraft source with embedded shell and four editable Pi mounts. Saved views include `Front base - Pi only`, `M3 Pi posts` and `DIN 562 pocket`. |
| **HOLD** `kevin-front-case-top.sc` | SolidCraft lid with an embedded shell, fan land, grille, hex seats and stepped bridges. |
| **HOLD** `kevin-front-case-bottom.stl` | Bottom, proposed orientation (floor on the bed), 139.5 × 127.4 × 60 mm |
| **HOLD** `kevin-front-case-top.stl` | Lid, proposed orientation (lid face on the bed), 139.5 × 78.8 × 30.8 mm |
| `build.py` | `python build.py <out-dir>` exports both halves through `solidcraft-cli` and makes the reference models with numpy, trimesh and manifold3d. |
| `preview-front-base.png`, `preview-pi-m3.png` | Current base and detail of the square nut entry and M3 clearance hole. |
| `preview-screen.png` | The screen in the front: on the frame, from the side, exploded, the ribbon, from underneath |
| `preview-assembly.png` | The case alone, on the frame with the rear case, both from above, lid off, the cable openings, exploded |
| `preview-lid-and-bottom.png` | Historical view of the earlier lid and base. See the [current grilles](#lid-exhaust). |
| `preview-power-entry.png` | Earlier four-wire layout. The floor opening is unchanged. |
| `preview-lid-screw-blocks.png` | The lid screws' blocks, both cases |
| `LICENSE` | CC BY-NC-SA 4.0 |

## Where the shapes come from

A remix of Squirrelbrain's **RatRig V-Minion Electronics Enclosure**
(https://www.printables.com/model/303376-ratrig-v-minion-electronics-enclosure), licence **CC BY-NC-SA 4.0**, so
this folder carries the same licence, not the repository's GPL-3.0. His parts are not included: get the
`CASE_CABLE_PASSTHROUGH` baffle from his page. Nothing of his mesh is copied; these were measured from his parts
and redrawn:

- The section: 60 mm tall, split at 29.16 mm, 5 mm walls, 4 mm floor, 3 mm lid. His 12.17 mm chamfer along the
  lid's front edge and the 14.67 mm one under it went with the front wall; the foot of the new front has a 45°
  chamfer under it, as his underside has.
- The bevels at the baffle end, taken as planes from his parts: a 4.5 mm chamfer along the end's top edge, which
  runs on to the front, and a 9.5 mm one under it, which runs out over 9.5 mm where the screen's side wall
  starts. His 11.17 mm corner bevel, its two facets and the bevel by the Y idler went with the front wall.
- The vent slots: 3 mm wide at 6 mm pitch. His lid has 13 across its front chamfer; until 2026-12-26 this lid had
  the rear case's fifteen there, at the same distances from the bed extrusion. The lid's front edge is now the
  screen's, so that row is gone: twelve of the fifteen positions are slots in the floor, under the screen's foot
  (the first three are where the power comes in).
- The cut round the corner bracket: above the seam his lid steps round the cast bracket (8 mm clear of each
  leg, a diagonal along its web); below the seam the corner is square. The same outline is used here, mirrored.
  The triangle over the square corner is open, as his: the bracket sits in it. (A simplified solid model of the
  bracket overlaps this outline by the same amount as his own lid does.)
- The cable baffle seat: his `CASE_CABLE_PASSTHROUGH` (the square-to-round piece, 38 mm flange, four M3 on
  32 × 32 mm), 37 mm from the front face, on M3x5x4 heat-set inserts as his. The seat is his: a rim 1.5 mm proud
  with a sloped outer edge, a recess 1.5 mm into the wall cut to the flange's keyed outline (notched on all four
  sides) with 0.3 mm round it, a 22 mm hole flared to 28 inside, and a wall 5.5 mm thick behind it. His part sits
  flush with the rim.
- The cable opening toward the other case: his lid has a 16 mm slot in its cross-piece wall, open from the seam
  up, with an 8 mm half-round notched into the lid, 47.5 to 63.5 mm out from the bed extrusion. On kevin the Y
  cable chain feeds into it. This case has the mirror of it, so the two openings face each other across the
  30 mm cross piece (the owner, 2026-12-25: UART and USB run between the cases through them). Both openings are
  a quarter larger than his (the owner, 2026-12-25): a 20 mm slot, 45.5 to 65.5 mm out, and a 10 mm half-round.

## How it sits on the frame

His rear case bolts to the rear face of the cross piece and to the bed extrusion, with its vent slots toward the
back of the printer and the cable baffle facing outward. This case is the mirror image: it bolts to the **front**
face of the cross piece and to the bed extrusion, its screen faces the **front** of the printer, and the baffle
faces outward.

The frame was measured from his full machine model, "RatRig_V-Minion with SB Mods 301223.step"
(https://www.printables.com/model/310673-ratrig_v-minion-with-sb-mods), which has his Z Drive V2 and drag chains,
as kevin does; `docs/frame-geometry.md` has the whole list. Measured from the bed extrusion's side face outward (X)
and from the cross piece's front face forward (Y), in mm:

| Frame part | Where | What the case does |
|---|---|---|
| Cast corner bracket | X 0–35.5, Y 0–35.5, upper slot | Lid follows his outline round it; bottom stays square under it |
| Corner plate, 3 mm, on the cross piece and column | X 55–145 | Wall stands 4 mm off from X 54 |
| That plate's M6 heads | X 70, 100, 130 (lower slot), X 130 (upper) | 12 mm clearance holes |
| Y idler, 5 mm proud of the bed extrusion, 66.5 mm tall | Y 80–128 | Wall stands 6 mm off from Y 79 and runs on forward as the screen's side wall, 1 mm from the idler. The case's foot is at Y 127.4, 0.6 mm behind the idler's face |
| The idler's M6 heads, 11 mm proud | Y 90, both slots | 12 mm clearance holes; the upper head ends 0.5 mm from the edge of the screen's plate, which is why the screen sits 1 mm off centre |
| Side leg, 20 mm tall | X 145 on | Case ends at X 139.5, as his does |
| Bed, underside | 33 mm above the lid | The screen's top is 21 mm under it |
| MGN15 carriage, over the bed extrusion's edge | 4 mm above the lid | Lid screws are countersunk flush |
| Bed carriage plate | Forward edge reaches Y 107.9 mm in the travel model | [Sweep](../../tools/checks/results/2026-12-28-carriage-sweep.txt) gives 8 mm to the screen plate at the nearest moving screw. External bezel excluded. |

**Assembly hold, 2026-12-28.** The printed revisions use a different shell from the
[December 26 changes](../../docs/decisions.md#cases). The [frame check](../../tools/checks/results/2026-12-28-case-on-frame.txt)
finds three obstructions with the currently committed files.

- [#28](https://git.farh.net/farhoodlabs/printer-kevin/issues/28) covers the two corner plate bolt heads
  at X130 and Z45/75. They catch the rising lid at 2 and 11 mm respectively. The screen plate
  clearance in [#63](https://git.farh.net/farhoodlabs/printer-kevin/issues/63) is separate.
- [#67](https://git.farh.net/farhoodlabs/printer-kevin/issues/67) covers the base. It clears when seated.
  On the previous installation path, even with both idler M6 heads absent, the base intersects
  the idler by 1137.5 mm³ at 6 mm forward. Other paths and physical fit remain unverified.

This check omits the external cable baffle. Review both paths before changing either part.

At Y185 on the 25° mount, the [Y-chain bed bracket](../y-chain/) clears the back plate
by 2.73 mm and the 123 mm bezel by 7.68 mm. The links stay over 28 mm from the plate
at the sampled positions that fit the bend. Verify the home offset, loose wires and actual link count. DJ_Designs' spool
holder (Printables 548546) is a separate reference on this side of the printer.

## Inside

- **Pi.** Right side up on four posts, 13.3 mm above the floor. That puts its USB and Ethernet sockets at the
  height they have in his case and leaves room for wires under the board. The sockets face the baffle end, 29 mm
  from the end wall as in his, and the two USB 3 sockets are in line with the baffle's hole. The GPIO header runs
  along the front, under the leaning screen: jumper plugs on it, taken as reaching 42 mm above the underside, are
  1.7 mm behind the back of the screen's board.
- **Getting the Pi out.** The screen leans over the Pi's front edge, and the block for the screen's upper screw
  by the idler stands over its corner. So: screen off (four screws from the front), the Pi's four screws out,
  lift it 12 mm, slide it 9 mm toward the baffle, lift it out. In the model that path touches nothing.
- **Side ports.** USB-C, the two HDMI sockets and the audio jack face the back, inside the case, as all the Pi's
  cabling is internal (the owner, 2026-12-25). A USB-C plug has about 32 mm before the cross-piece wall.
- **SD card.** At the end by the bed extrusion, 8 mm from the wall. That is not enough to slide the card out:
  take the Pi off its four screws to change it.
- **Cables.** Wires from the rear case and the Y chain come in through the half-moon and drop behind the Pi.
  The outward end has no other opening than the baffle. The flat notch that was at the seam
  beside it was the screen ribbon's way out when the screen stood outside the case, and went on 2026-12-26.
- **Screen.** The case has no front wall. From 79 mm forward, where the Y idler starts, both side walls are the
  bottom's, full height, and run on to the plane of the screen's face, which leans back 25° from upright. The
  screen's back plate ([`../screen-mount/`](../screen-mount/)) with the LCD and the front frame already printed
  for it drops in between them, square to its face, onto four blocks on the side walls: two on the floor in the
  front corners, two under the lid's level. Four countersunk M3 go through the frame and the plate into hex nuts
  in the blocks. A chin under the frame's lower edge joins the two walls at the foot. A wedge on the plate's top
  edge carries the plane of the frame's top face back down to the lid, whose top stops against it with a rib
  under its free edge. See `preview-screen.png`.
- **Where the screen ends up.** Its face is 0.6 mm behind the idler's face at the foot and leans back from
  there. Its top is 71.8 mm above the extrusions' underside: 11.8 mm above the lid and 5.3 mm above the idler's
  top. The frame's lower front edge is 8.7 mm above the underside, 25 mm above the table on his 16.5 mm feet;
  nothing is lower than the case's floor. It is 23.4 mm deeper than the old front wall, where the console was 55.
- **What that cost.** The screen is 25° from upright where the mount on the machine now is 45°: it is read from
  in front and above, not from straight above. A flatter screen is a deeper case: each 5° adds about 6 mm at
  the foot, and 45° would put it 28 mm past the idler again.
- **Ribbon.** All inside the case: out of the screen's socket at the baffle side, along the back of the LCD's
  board in the plate's window, back over the Pi across GPIO pins 13 to 26, then across to the Pi's display socket
  by the SD card. About 155 mm by that route, so a 200 mm ribbon (15 conductors, 1 mm pitch). It lies on the
  header where it crosses, so those pins cannot carry plugs.
- **GPIO header.** Pins 1 to 12 and 27 to 40 take plugs; pins 13 to 26 are under the ribbon. What kevin has on
  the header fits without moving a signal: the SKR 2's UART on pins 6, 8 and 10, the lid fan on 5 V (pin 4) and
  a ground, the filament sensor's two signals on pins 29 and 31 with a ground on 30 or 34. The sensor's 3.3 V
  comes from pin 1. GPIO27 on pin 13 stays unused. The plate has a notch beside its window so that plugs
  on pins 1 to 4 clear it.
- **Power.** One 24 V pair enters through the chamfered 14 × 10 mm oval in the floor, 25 to 39 mm
  from the bed extrusion, between the Pi and the screen foot. The [entry check](../../tools/checks/pi_mounts.py)
  follows two Ø4.5 mm gauges around a trial 9 mm radius bend over the tie-down under the Pi.
  The bridge takes ties up to 3.6 mm wide. Check the actual leads, bend radius, tie and installed
  route in [#25](https://git.farh.net/farhoodlabs/printer-kevin/issues/25). The 5 V wiring stays inside.
- **Air.** A 40 × 40 × 10 mm exhaust fan (5 V from the Pi's supply) hangs under a honeycomb
  grille in the lid at the back, 8.1 mm above the tallest modeled socket. Air comes
  in through twelve slots in the floor under the screen's foot, 3 × 7.5 mm each, rises in front of the Pi, crosses
  its component side, which faces up, and leaves through the lid.
- **Which half carries which wall.** Behind 79 mm the two frame-side walls are full height on the bottom only
  where they are plain, past the half-moon on the cross-piece side, and the rest hangs from the lid, as on his.
  From 79 mm forward everything is the bottom's. That puts the clearance hole for the idler's upper bolt in the
  bottom's wall (the bolt goes in through it), and it splits the baffle seat above the seam: the lid has the part
  behind 79 mm, the bottom the 10 mm in front with the upper front insert.

## Hardware

- 3 × M5 screws, about 10 mm, and T-nuts, all in the lower slots as his: one into the cross piece (X 41, his
  position), two into the bed extrusion (Y 23, his, and Y 70; his second is at 93, where the idler is). Heads are
  inside the case. Fit them before the Pi: the one at Y 70 is under its SD-card end.
- Lid hardware includes 2 × M3×10 countersunk screws, 1 × M3×40 cap screw and 3 thin M3 DIN 562 square nuts. Each nut
  slides into a block 13 mm wide. Two are corbels on the full-height walls. The one by the baffle end, where the
  bottom's wall stops at the seam, is split at the seam (the owner, 2026-12-25): the lower half is on the bottom's
  wall with the nut in it, the upper half hangs from the lid, and the M3×40 goes through both with its head flush
  in the lid. It is 6.5 mm nearer the cross piece than his post, to stay clear of a plug in the USB 2 sockets. See
  `preview-lid-screw-blocks.png`.
- Screen: 2 × M3×25 (lower) and 2 × M3×30 (upper) countersunk screws and 4 × M3 hex nuts. The lower nuts slide
  into their blocks sideways, from the middle of the open front. The upper nuts drop into their blocks from the
  top; the plate's wedge covers the slots. The upper screws are 5 mm longer so that the nut by the baffle is clear
  of the baffle seat's upper front insert: with M3×25 there was 0.2 mm between them. That block hangs back
  beside the lid's end wall, which is 1.5 mm thinner there so that the block has 1.9 mm of plastic outside the
  nut. The LCD's own screws are listed with the plate.
- Reamed Pi — 4 × M3×10 socket head screws and 4 × M3 thin square nuts (DIN 562). See [Pi M3 mounts](#pi-m3-mounts).
- The 5 V 4010 fan uses four M3×16 socket heads from inside and four regular M3 hex nuts from outside.
- His `CASE_CABLE_PASSTHROUGH` baffle, 4 × M3x5x4 heat-set inserts and 4 × M3×8 screws.

## Lid exhaust

![Rear and front 4010 grilles with the nuts recessed](../rear-case/preview-hex-lids.png)

The front grille is on the right. Its centre stays at X88, Y31. Follow the
[common hardware and fit checks](../rear-case/#lid-exhaust) with the lid off.
The exterior-down front lid was sliced in Bambu Studio 02.09.02.65 for the A1 mini
and P1S with a 0.4 mm nozzle, 0.20 mm Standard, Generic PETG, textured PEI and supports
off. All four fan hex seats show perpendicular spans on layers 23 and 24 before the
circular walls on layer 25. Physical fit and bridge sag remain unverified.
The fan moves 4 mm inward. The closest modeled gap to a Pi component is 5.1 mm
at a screw head. Check actual socket heights, plugs and leads. The buck converter
and its wiring are still absent from the fit model.

## Front bottom in Bambu Studio

With the floor down and the same profiles as the lid, both slices show two perpendicular
spans before the circular screw walls at [all seven seats](../../tools/checks/results/2026-12-27-front-bottom-bambu.txt).
The Pi posts use layers 66–68, the split lid post 125–127 and the two tall posts 265–267.
The full base takes an estimated 92.63 g over 300 layers, 4 h 03 min on the A1 mini or 3 h 11 min on the P1S.
Only nut fit in the rear split-post sample has been checked physically.

## Pi M3 mounts

[Issue #53](https://git.farh.net/farhoodlabs/printer-kevin/issues/53) tracks both fit failures.
The [published base at 37947a3](https://git.farh.net/farhoodlabs/printer-kevin/src/commit/37947a36560834768053ff90e13de337f9eb3ed3/parts/front-case)
has Ø2.9 mm bores and 5.3 mm wide hex seats for M2.5 hardware. Both interfere with the intended M3
hardware. The local revision changes all four bores and seats. Its pockets require thin square nuts.

**HOLD.** These posts assume the owner's Pi already accepts M3 screws. Check the actual board holes and head
clearance at the USB-C connector and GPIO header. The model assumes a 1.6 mm board, Ø5.5 × 3 mm screw heads,
no loose washers and [DIN 562 thin square nuts](https://www.westfieldfasteners.co.uk/Datasheets/Nut_SqThin_M.pdf)
measuring 5.5 × 5.5 × 1.8 mm. A thicker square nut changes the fit.

![SolidCraft detail of the Pi post and side-loading nut pocket](preview-pi-m3.png)

The four 13 mm square feet have 1.5 mm corner bevels and Ø6.8 mm integral washers like the SKR mounts.
Each washer rises 3 mm above the shoulder at Z14.3, including a 0.4 mm transition at 45°. The board
stays at Z17.3. The foot at X19.1 Y91 joins the lower screen block over 1 mm. The added plastic clears
the modeled hex nut insertion path by 1.19 mm and the trial 24 V leads by 1.65 mm.

The four Ø3.4 mm bores are 10 mm deep. Centers remain 58 × 49 mm apart.
An M3×10 screw ends at Z8.9, leaving 1.6 mm to the blind bottom. The slot opens 6.7 × 2.4 mm.
The 6 × 2.4 mm seat has a flat stop 2.85 mm past the screw axis. The floor stays level at Z10.6.

Proposed fit check with the lid and screen off, in case coordinates (positive X toward the baffle, positive Y toward the screen)

1. Before fitting the Pi, slide the nuts in flat. At X77.1 Y42 insert from −X. At the other three
   posts insert from −Y. Slide to the stop, confirm alignment through the bore and keep the case level.
   Loose nuts can slide out before the screws engage.
2. Bring the Pi in 9 mm toward the baffle from its final position. At 12 mm above the posts, slide it back
   over the posts and lower it. Check all four seats and start each screw loosely.
3. At X19.1 Y91 the screen block restricts vertical access. Lower the screw beside the block at X28.1 Y79
   until the tip is just above the board. Move 9 mm toward the bed extrusion, then 12 mm toward the screen.
   Check that a slim 2.5 mm hex key can reach vertically. Confirm the screw head clears components on the actual board.

The [hardware path check](../../tools/checks/pi_mounts.py) tests nominal geometry. It cannot establish
bridge sag, nut retention, finger or tweezer access, or fit on the reamed board. Check those physically.
The [printer assembly](../../cad/) now links [the M3 base](kevin-front-case-bottom.sc) used for
the STL. Both use the same four Pi posts and three Ø3.40 mm lid bores. The short Ø3.42 mm
relief belonged to the earlier embedded copy. [Installed checks](../../tools/checks/results/2026-12-28-cad-cases.txt)
cover board and fan hardware. The separate [frame issues](#how-it-sits-on-the-frame) remain open.

## Print assumptions under review

Unvalidated assumptions include PETG, no supports. The largest unsupported faces are the nut slots' ceilings and the tops of the bolt holes.
Each lid block has 3.5 mm either side of the seat and 3.15 mm at the mouth.
Each Pi foot has 3.5 mm on each side of the seat. The corner bevels leave 1.65 mm on each side
at the outer face of the opening. The 1.3 mm roof under the washer includes the two bridge steps.
The first step leaves a 6 × 3.6 mm opening and the second a
3.6 mm square before the round bore.

## Earlier screw review (2026-12-25, before square nuts)

The owner asked whether each fastener is where it is for a reason that still holds. What changed:

- **Earlier hex pockets were turned 30°.** A hex nut slides in on its flats, corner first. The pockets had a flat at the
  far end, so the nut stopped 0.3 mm short of the screw hole. Now a corner of the pocket is at the far end.
- **Lid screw posts.** They were round posts, 8.5 and 9.5 mm across, with the nut slot cut most of the way through
  near the top (the owner: "almost no meat"). Each is now a block, as under Hardware.

What stayed, and why:

- **Frame screws.** The corner plate covers the cross piece's slots from 55 mm out, and the idler and the cast
  corner bracket take the ends of the bed extrusion's, so 41, 23 and 70 mm are what is left.
- **Lid posts.** A stands at the middle of the bed-extrusion wall. B stands between the corner plate's bolt heads
  (100 and 130 mm). E is as far forward on
  the end wall as the baffle seat and a USB 2 plug allow. The lid's front edge has no screw: it stops at the
  screen's wedge with a rib under it, and a post in the front outward corner would stand in the way of an
  Ethernet plug.

## Not done yet

- Verify the revised Pi mounts with actual hardware and check the plate and screen frame between
  the side walls. The model allows 0.5 mm per side.
- The DSI ribbon is not modelled, only the space it passes through, and which way its contacts face after the
  folds has not been worked out.
- kevin's own feet (the 16.5 mm is his model's), and the height of real jumper plugs on the GPIO header.
- Logos (left out for now, the owner, 2026-12-25).
