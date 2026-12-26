# Front electronics case

A second case in Squirrelbrain's style, for the corner in **front** of the V-Minion's cross piece. It holds the
Raspberry Pi 4, right side up on four fixed posts, and a 10 A relay module, so the rear case is left to the SKR 2.
It has a 5 V exhaust fan in the lid. Drawn 2026-12-25.
**Not yet printed or fitted: everything below was checked in the model only.**

Until the evening of 2026-12-25 the Pi sat upside down on Squirrelbrain's `Pi4_MOUNT`, in an opening in the front
wall. The owner dropped the mount: none of the Pi's ports has to reach an outside face, since all its cabling is
inside the case. In this mirrored corner the mount could only go in upside down, which needed an air intake cut
into the floor, and its opening left the lid 0.65 mm thick beside the corner bevels. That version is in this
repository's history.

| File | What it is |
|---|---|
| `kevin-front-case-bottom.stl` | Bottom, as it prints (floor on the bed), 139.5 × 104 × 57 mm |
| `kevin-front-case-top.stl` | Lid, already turned for printing (lid face on the bed), 139.5 × 104 × 30.8 mm |
| `build.py` | Source: `python build.py <out-dir>` (numpy, shapely, trimesh, manifold3d) |
| `preview-assembly.png` | The case alone, on the frame with the rear case, both from above, lid off, the cable openings, exploded |
| `preview-lid-and-bottom.png` | The lid's exhaust grille seen from the frame corner, and the bottom from both sides |
| `preview-corner-and-inside.png` | The corner by the Y idler, alone and on the frame, and the inside seen from the frame corner |
| `LICENSE` | CC BY-NC-SA 4.0 |

## Where the shapes come from

A remix of Squirrelbrain's **RatRig V-Minion Electronics Enclosure**
(https://www.printables.com/model/303376-ratrig-v-minion-electronics-enclosure), licence **CC BY-NC-SA 4.0**, so
this folder carries the same licence, not the repository's GPL-3.0. His parts are not included: get the
`CASE_CABLE_PASSTHROUGH` baffle from his page. Nothing of his mesh is copied; these were measured from his parts
and redrawn:

- The section: 60 mm tall, split at 29.16 mm, 5 mm walls, 4 mm floor, 3 mm lid, a 12.17 mm chamfer along the
  lid's front edge and a 14.67 mm one under it.
- The bevels at the baffle end, taken as planes from his parts: an 11.17 mm bevel on the corner beside the front
  face, the two sloping facets that join it to the front's chamfers, a 4.5 mm chamfer along the end's top edge
  and a 9.5 mm one under it.
- The corner by the Y idler: his case's other corner on that face, a 4.67 mm bevel and two facets, as planes from
  his parts. It is 6 mm further in than his, with the end wall, which stands off the bed extrusion there for the
  idler.
- The vent slots: 3 mm wide at 6 mm pitch, across the lid chamfer. His lid has 13. This one has the rear case's
  fifteen, at the same distances from the bed extrusion, so the two rows face each other across the cross piece
  (the owner, 2026-12-25).
- The front wall is plain, where his has the opening for the Pi mount.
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
face of the cross piece and to the bed extrusion, its vent slots face the **front** of the printer, and the baffle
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
| Y idler, 5 mm proud of the bed extrusion | Y 80–128 | Wall stands 6 mm off from Y 79 |
| The idler's M6 heads, 11 mm proud | Y 90, both slots | 12 mm clearance holes |
| Side leg, 20 mm tall | X 145 on | Case ends at X 139.5, as his does |
| Bed, underside | 33 mm above the lid | |
| MGN15 carriage, over the bed extrusion's edge | 4 mm above the lid | Lid screws are countersunk flush |

Checked in the model: no contact with any of these (1 mm or more to each), the Pi lowers straight onto its posts,
the lid lifts straight off, and his baffle seats flush.

Beside the idler, about 1.2 mm of wall is left between the corner's lower facet and the clearance hole for the idler's
lower bolt. That is the thinnest place in the shell; the idler hides it.

Two of kevin's parts are not in that model, so this case has **not** been checked against them: the Y drag chain
(Squirrelbrain's Y-axis chain on 6d6178's fixed frame mount, Printables 155232 and 445573) and the spool holder
(DJ_Designs' front-mounted one, Printables 548546), which is on the same side of the printer as this case. The
owner's plan is to work the spool holder round the case (2026-12-25).

## Inside

- **Pi.** Right side up on four posts, 13.3 mm above the floor. That puts its USB and Ethernet sockets at the
  height they have in his case and leaves room for wires under the board. The sockets face the baffle end, 29 mm
  from the end wall as in his, and the two USB 3 sockets are in line with the baffle's hole. The GPIO header runs
  along the front wall, 4.5 mm from it.
- **Side ports.** USB-C, the two HDMI sockets and the audio jack face the back, inside the case, as all the Pi's
  cabling is internal (the owner, 2026-12-25). A USB-C plug has about 32 mm before the cross-piece wall.
- **SD card.** At the end by the bed extrusion, 8 mm from the wall. That is not enough to slide the card out:
  take the Pi off its four screws to change it.
- **Relay.** HiLetgo 10 A module on its 45 × 20 mm M3 pattern, on 6 mm posts, 9 mm square, with nut slots that open toward each other, along the
  cross-piece wall. It switches 24 V DC, so there is no divider.
- **Cables.** Wires from the rear case and the Y chain come in through the half-moon and drop behind the Pi,
  beside the relay. A flat notch at the seam beside the baffle takes thin wires.
- **Screen.** The Waveshare 4.3" screen hangs in front of the front wall on its own bracket
  ([`../screen-mount/`](../screen-mount/)). Three hex nuts drop into pockets in the inner face of the front wall,
  below the seam, for the bracket's screws. Three more screws go down through the floor, 24 mm behind the front
  wall, into the lip of the bracket under it. A notch 20 mm wide and 6 mm tall in the lower edge of the lid's front
  wall lets the DSI ribbon out; it is laid over the bottom's wall before the lid goes on. The earlier screen
  mount clamped to the bed extrusion, in the corner this case fills.
- **Power** (the owner, 2026-12-25: 24 V and 5 V feeds in heavy silicone, in at the bottom front corner by the bed
  extrusion). An oval hole 14 × 10 mm through the floor, 12 to 26 mm from the bed extrusion and 72 to 82 mm from
  the cross piece, with both edges chamfered. It takes four wires up to 4.5 mm across, two by two. The wires come
  up under the Pi's SD-card end, which is 11.9 mm above the floor. A tie-down bridge on the floor, centred 15 mm behind the
  hole's centre, (zip ties up to 3.6 mm wide) takes the pull off the plugs. The screen bracket's lip stops short of this
  corner. See `preview-power-entry.png`.
- **Air.** A 40 × 40 × 10 mm exhaust fan (5 V, off the Pi's supply; the owner, 2026-12-25) hangs under a honeycomb
  grille in the lid at the back, over the relay (19 mm above it, 11.6 mm above the Pi's tallest socket). Air comes
  in through the slots along the lid's front edge, crosses the Pi's component side, which faces up, and leaves at
  the back. The floor is solid. The grille is the same as the rear case's intake.
- **Which half carries which wall.** The two frame-side walls are full height on the bottom only where they are
  plain: past the half-moon on the cross-piece side and up to the idler on the bed-extrusion side, each stopping
  short of the frame-bolt hole in the upper slot. The rest hangs from the lid, as on his.

## Hardware

- 4 × M5 screws, about 10 mm, and T-nuts. Three are in the lower slots as his: one into the cross piece (X 41, his
  position), two into the bed extrusion (Y 23, his, and Y 70; his second is at 93, where the idler is). The fourth
  is new, in the bed extrusion's upper slot at Y 68: the screen hangs on this case, and a press on it tries to roll
  the case about the lower row. Heads are inside the case. Fit them before the Pi: the one at Y 70 is under its
  SD-card end.
- 3 × M3×10 countersunk screws and 3 × M3 hex nuts for the lid (his has three screws too). Each nut slides into a
  block 13 mm wide. Two are corbels on the full-height walls. The one by the baffle end is a 10 × 13 mm column from
  the floor, 6.5 mm nearer the cross piece than his post, to stay clear of a plug in the USB 2 sockets. See
  `preview-lid-screw-blocks.png`.
- Pi: 4 × M2.5×8 screws and 4 × M2.5 hex nuts. The nuts slide into slots in the posts. The Pi's holes are
  2.7 mm, so M3 does not fit.
- 4 × M3×6 or ×8 screws and 4 × M3 hex nuts for the relay. Slide the nuts in from between the posts.
- 3 × M3 hex nuts in the front wall for the screen bracket, and 3 × M3×8 screws down through the floor into it.
- Fan: a 5 V 4010 fan, 4 × M3×16 countersunk from above through the grille corners and the fan, hex nuts
  underneath.
- His `CASE_CABLE_PASSTHROUGH` baffle, 4 × M3x5x4 heat-set inserts and 4 × M3×8 screws.

## Print

PETG, no supports. The largest unsupported faces are the nut slots' ceilings and the tops of the bolt holes.
Round each lid nut there is 3.6 mm of plastic either side and 4 mm above. The relay's posts leave 2.1 mm beside
the nut, the Pi's 1.85 mm.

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
  corner bracket take the ends of the bed extrusion's, so 41, 23 and 70 mm are what is left. The screen added a
  fourth, in the bed extrusion's upper slot at 68 mm.
- **Lid posts.** A stands at the middle of the bed-extrusion wall. B stands between the corner plate's bolt heads
  (100 and 130 mm), past the relay, which fills the cross-piece wall from 60 to 110 mm. E is as far forward on
  the end wall as the baffle seat and a USB 2 plug allow. The front edge has no screw: the Pi's header is 4.5 mm
  from the front wall, and a post in the front outward corner would stand in the way of an Ethernet plug.

## Not done yet

- The DSI ribbon's route inside the case is worked out on paper only (see the screen mount's README).
- Logos (left out for now, the owner, 2026-12-25).
