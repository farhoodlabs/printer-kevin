# Front electronics case

A second case in Squirrelbrain's style, for the corner in **front** of the V-Minion's cross piece. It holds the
Raspberry Pi 4, right side up on four fixed posts, and a 10 A relay module, so the rear case is left to the SKR 2.
It has a 5 V exhaust fan in the lid, and its front is the screen. Drawn 2026-12-25, front redrawn 2026-12-26.
**Not yet printed or fitted: everything below was checked in the model only.**

![the screen set into the front](preview-screen.png)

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
| `kevin-front-case-bottom.stl` | Bottom, as it prints (floor on the bed), 139.5 × 127.4 × 60 mm |
| `kevin-front-case-top.stl` | Lid, already turned for printing (lid face on the bed), 139.5 × 78.8 × 30.8 mm |
| `build.py` | Source: `python build.py <out-dir>` (numpy, shapely, trimesh, manifold3d) |
| `preview-screen.png` | The screen in the front: on the frame, from the side, exploded, the ribbon, from underneath |
| `preview-assembly.png` | The case alone, on the frame with the rear case, both from above, lid off, the cable openings, exploded |
| `preview-lid-and-bottom.png` | The lid's exhaust grille seen from the frame corner, the bottom from both sides, the lid's inside |
| `preview-power-entry.png` | Power coming up through the floor at the front corner |
| `preview-lid-screw-blocks.png` | The lid screws' blocks, both cases |
| `preview-lid-off.png` | The lid's corner by the column, notched round the corner plate's upper bolt heads, lid on and raised |
| `preview-nut-slots.png` | The nut slots as redrawn on 2026-12-26, one of each kind, with a nut at its mouth |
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
| That plate's M6 heads, standing 9 mm off the cross piece | X 70, 100, 130 (lower slot); X 130 again, 45 and 75 mm up | 12 mm clearance holes in the bottom over the lower three. The lid is notched round the upper two, which stand over its wall |
| Y idler, 5 mm proud of the bed extrusion, 66.5 mm tall | Y 80–128 | Wall stands 6 mm off from Y 73, 7 mm behind the idler, and runs on forward as the screen's side wall, 1 mm from the idler. The case's foot is at Y 127.4, 0.6 mm behind the idler's face |
| The idler's M6 heads, 11 mm proud | Y 90, both slots | 12 mm clearance holes; the upper head ends 0.5 mm from the edge of the screen's plate, which is why the screen sits 1 mm off centre |
| Side leg, 20 mm tall | X 145 on | Case ends at X 139.5, as his does |
| Bed, underside | 33 mm above the lid | The screen's top is 21 mm under it |
| MGN15 carriage, over the bed extrusion's edge | 4 mm above the lid | Lid screws are countersunk flush |
| Bed carriage plate and the bed's screws | Move with the bed. The plate is 76 mm up and comes to a point over this case, 28 mm out. A bed screw in that point comes down to 67.8 mm; at firmware Y 185 it is 65 mm forward of the cross piece (from the model, not measured: `docs/frame-geometry.md`, "The bed's travel") | Through the whole Y travel: the screen's plate is 8.0 mm from that screw, the front frame 10 mm and the LCD 16.8 mm from anything that moves, the lid 4 mm under the carriage block |

Checked in the model: no contact with any of these (0.5 mm to the idler's upper bolt head, 1 mm or more to the
rest), the lid lifts straight off with the screen in place once the cable baffle is out of its seat (next section), the screen comes out square to its face with the lid
on, and his baffle seats flush.

Until 2026-12-26 this table stopped the bed 14.8 mm short of where it goes, and gave the carriage plate as a
rectangle (issue #30). [`tools/checks/carriage_sweep.py`](../../tools/checks/carriage_sweep.py) now takes the
bed, its carriage and every screw under it through the whole travel against both cases and the screen: the
figures above are from it.

Two of kevin's parts are not in that model, so this case has **not** been checked against them: the Y drag chain
(Squirrelbrain's Y-axis chain on 6d6178's fixed frame mount, Printables 155232 and 445573) and the spool holder
(DJ_Designs' front-mounted one, Printables 548546), which is on the same side of the printer as this case. The
owner's plan is to work the spool holder round the case (2026-12-25).

## Getting it on the frame, and the lid off (2026-12-26)

The audit (issue #28) found that the head of the corner plate's upper bolt held the lid down. Testing both halves
against the frame's own hardware ([`tools/checks/case_on_frame.py`](../../tools/checks/case_on_frame.py)) found
more than that. What holds now, in the model:

**The bottom does not go on by one straight move.** In its place it has 1 to 1.5 mm to the cross piece, the bed
extrusion, the corner plate's edge, the idler, the joining plate underneath and the cast bracket over its
corner. It goes on like this, before the Pi and the relay are in:

1. Take out the idler's two M6 bolts on this side (90 mm forward of the cross piece, both slots). The idler stays
   on its two M8 and its two M6 on the other side.
2. With the bed at the back, lower the bottom to the height of its place, 8 mm outward and 27 mm forward of it.
3. Move it in until it is 5.3 mm outward. There it passes between the idler's flange and the side leg with 0.3
   and 0.2 mm to spare. If that binds, tip its outer end up over the leg, which is 20 mm tall.
4. Slide it back until it is 6 mm forward of its place, push it in against the bed extrusion, then slide it back
   onto the corner plate's three lower bolt heads.
5. Put the idler's two bolts back through their holes in the wall, then the three M5.

It comes off the same way backwards. Until 2026-12-26 the wall stepped out round the idler 1 mm behind it, and
the bottom could not be put on at all; the step is now 7 mm behind the idler, which is what lets it stand 6 mm
forward in step 4. **This has only been done in the model**, and step 3 is tight.

**The lid lifts straight up**, after two things:

- The cable baffle comes out of its seat: its four screws out, and the baffle pulled 3.5 mm outward along its
  cables. Its flange is keyed into the seat in both halves, as on his, and one of its screws is in the lid.
- The bed goes to the back (home Y). Its carriage runs 4 mm over the lid's edge by the bed extrusion.

The lid's corner by the column is notched through its whole height, 12 mm along the cross piece and 6 mm deep.
The corner plate's two upper bolt heads (45 and 75 mm up) stand over the lid's wall there; until 2026-12-26 the
lid had a closed hole over the lower one, as his, which held it down from 2 mm of lift, and the upper one held
it from 11 mm. 2.4 mm of wall is left at the corner to close the end face. See `preview-lid-off.png`.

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
- **Relay.** HiLetgo 10 A module on its 45 × 20 mm M3 pattern, on 6 mm posts, 10 mm square, with nut slots on
  the floor that open toward each other, along the cross-piece wall. It switches 24 V DC, so there is no divider.
- **Cables.** Wires from the rear case and the Y chain come in through the half-moon and drop behind the Pi,
  beside the relay. The outward end has no other opening than the baffle: the flat notch that was at the seam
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
  a ground, the filament sensor's two signals on pins 29 and 31 with a ground on 30 or 34. Two things to hold
  to: the sensor's 3.3 V comes from pin 1, not pin 17, and a relay does not go back on GPIO27, which is pin 13
  (GPIO26 on pin 37, with the ground on pin 39, is free). The plate has a notch beside its window so that plugs
  on pins 1 to 4 clear it.
- **Power** (the owner, 2026-12-25: 24 V and 5 V feeds in heavy silicone, in at the bottom front corner by the bed
  extrusion). An oval hole 14 × 10 mm through the floor, 25 to 39 mm from the bed extrusion, in front of the Pi's
  edge and behind the screen's foot, with both edges chamfered; it takes four wires up to 4.5 mm across, two by
  two. They turn back under the Pi over a tie-down bridge on the floor (zip ties up to 3.6 mm wide). The corner
  itself is taken by the block for the screen's lower screw. See `preview-power-entry.png`.
- **Air.** A 40 × 40 × 10 mm exhaust fan (5 V, off the Pi's supply; the owner, 2026-12-25) hangs under a honeycomb
  grille in the lid at the back, over the relay (19 mm above it, 11.6 mm above the Pi's tallest socket). Air comes
  in through twelve slots in the floor under the screen's foot, 3 × 7.5 mm each, rises in front of the Pi, crosses
  its component side, which faces up, and leaves at the back. The grille is the same as the rear case's intake.
- **Which half carries which wall.** Behind 79 mm the two frame-side walls are full height on the bottom only
  where they are plain, past the half-moon on the cross-piece side, and the rest hangs from the lid, as on his.
  From 79 mm forward everything is the bottom's. That puts the clearance hole for the idler's upper bolt in the
  bottom's wall (the bolt goes in through it), and it splits the baffle seat above the seam: the lid has the part
  behind 79 mm, the bottom the 10 mm in front with the upper front insert.

## Hardware

- 3 × M5 screws, about 10 mm, and T-nuts, all in the lower slots as his: one into the cross piece (X 41, his
  position), two into the bed extrusion (Y 23, his, and Y 70; his second is at 93, where the idler is). Heads are
  inside the case. Fit them before the Pi: the one at Y 70 is under its SD-card end.
- Lid: 2 × M3×10 countersunk screws, 1 × M3×40 cap screw and 3 × M3 hex nuts (his has three screws too). Each nut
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
- Pi: 4 × M2.5×8 screws and 4 × M2.5 hex nuts. The nuts slide into slots in the posts. The Pi's holes are
  2.7 mm, so M3 does not fit.
- Relay: 4 × M3×8 screws and 4 × M3 hex nuts. Lay each nut on the floor between the posts and push it in. Not
  M3×6 any more: the nuts sit on the floor now, and a 6 mm screw would hold by 1.4 mm of thread.
- Put the relay's and the Pi's nuts in before their boards: the boards cover them. The lid's and the screen's
  are not under a board and can go in afterwards, the screen's before the screen.
- Fan: a 5 V 4010 fan, 4 × M3×16 countersunk from above through the grille corners and the fan, hex nuts
  underneath.
- His `CASE_CABLE_PASSTHROUGH` baffle, 4 × M3x5x4 heat-set inserts and 4 × M3×8 screws.

## Print

PETG, no supports. The largest unsupported faces are the nut slots' ceilings and the tops of the bolt holes.
Round each lid nut there is 3.6 mm of plastic either side and 4 mm above (3.0 and 3.1 mm at the slot's mouth).
The relay's posts leave 2.1 mm beside the nut and 3.0 mm above it (1.5 and 2.0 mm at the mouth), the Pi's
1.85 mm beside and 1.2 mm above (1.45 and 0.8 mm at the mouth).

## Screws, looked at again (2026-12-25)

The owner asked whether each fastener is where it is for a reason that still holds. What changed:

- **Every nut pocket was turned 30°.** A nut slides in on its flats, corner first. The pockets had a flat at the
  far end, so the nut stopped 0.3 mm short of the screw hole. Now a corner of the pocket is at the far end.
- **Relay posts.** The slot of the post nearest lid post B opened 1.3 mm from that post, so no nut could go in.
  All four slots now open toward the space between the posts. The posts went from 8 to 10 mm square.
- **Lid screw posts.** They were round posts, 8.5 and 9.5 mm across, with the nut slot cut most of the way through
  near the top (the owner: "almost no meat"). Each is now a block, as under Hardware.

What stayed, and why:

- **Frame screws.** The corner plate covers the cross piece's slots from 55 mm out, and the idler and the cast
  corner bracket take the ends of the bed extrusion's, so 41, 23 and 70 mm are what is left.
- **Lid posts.** A stands at the middle of the bed-extrusion wall. B stands between the corner plate's bolt heads
  (100 and 130 mm), past the relay, which fills the cross-piece wall from 60 to 110 mm. E is as far forward on
  the end wall as the baffle seat and a USB 2 plug allow. The lid's front edge has no screw: it stops at the
  screen's wedge with a rib under it, and a post in the front outward corner would stand in the way of an
  Ethernet plug.

## Nut slots (2026-12-26)

The rear case's bottom was printed with the same slots this case had, and the owner found the nuts obnoxious to
get in ([rear case README](../rear-case/README.md), issue #31). This bottom was not printed, so the same change
was made here before it is. In all fifteen seats:

- the relay's four slots have the case's floor as their floor. They started 1.4 mm above it with a square edge;
- each M3 slot is 3.0 mm deep for a 2.4 mm nut (they were 2.6 or 2.7), each M2.5 slot 2.6 mm for a 2.0 mm nut
  (2.4). The face the screw pulls the nut against is where it was, except in the relay's posts and the screen's
  upper blocks;
- each slot opens out toward its mouth:

  | Slots | Opens out over the last | Wider, each side | Deeper |
  |---|---|---|---|
  | Lid, three | 3 mm | 0.6 mm | 0.8 mm above and below |
  | Relay, four | 3 mm | 0.6 mm | 1.0 mm above (the floor is below) |
  | Pi, four | 2 mm | 0.4 mm | 0.4 mm above, 0.8 mm below |
  | Screen, lower two | 3 mm | 0.6 mm | 0.5 mm toward the back |
  | Screen, upper two | 3 mm | 0.4 mm | 0.8 mm toward the front |

  The Pi's and the screen's open less than the others because there is less plastic round them: 1.85 mm beside
  a Pi nut, 1.6 mm beside the upper nut by the baffle, and 1.2 mm of block behind the upper slots at the top;
- the hex seat on the screw's line is unchanged in plan, so no nut can turn.

Two things follow. The relay needs M3×8 screws (see Hardware). The screen's upper slots grew toward the front,
so those nuts sit 0.3 mm nearer the plate; the M3×30 still goes right through them.

![one of each kind of slot](preview-nut-slots.png)

[`tools/checks/front_case_nuts.py`](../../tools/checks/front_case_nuts.py) pushes a nut into each seat in the
model and measures each slot in the file. All fifteen pass. Run on the bottom as it was, it fails the relay's
four: a nut on the floor meets the post. **Not printed.** Whether it is easy with real nuts is not known.

## Not done yet

- Putting the bottom on the frame has been done in the model only, and its passage between the idler's flange
  and the side leg is 0.3 and 0.2 mm ("Getting it on the frame").
- Nothing is printed. The fit of the plate and the printed front frame between the side walls (0.5 mm each
  side) is from the scripts that drew them, not from the parts.
- The DSI ribbon is not modelled, only the space it passes through, and which way its contacts face after the
  folds has not been worked out.
- kevin's own feet (the 16.5 mm is his model's), and the height of real jumper plugs on the GPIO header.
- Logos (left out for now, the owner, 2026-12-25).
