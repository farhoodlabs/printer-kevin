# Front electronics case

A second case in Squirrelbrain's style, for the corner in **front** of the V-Minion's cross piece. It holds the
Raspberry Pi 4 on Squirrelbrain's own `Pi4_MOUNT` (unmodified) and a 10 A relay module, so the rear case is left to
the SKR 2. It has a 5 V exhaust fan in the lid. Drawn 2026-12-25.
**Not yet printed or fitted: everything below was checked in the model only.**

| File | What it is |
|---|---|
| `kevin-front-case-bottom.stl` | Bottom, as it prints (floor on the bed), 139.5 × 104 × 57 mm |
| `kevin-front-case-top.stl` | Lid, already turned for printing (lid face on the bed), 139.5 × 104 × 30.8 mm |
| `build.py` | Source: `python build.py <out-dir> [Pi4_MOUNT.stl]` (numpy, shapely, trimesh, manifold3d). His mount's STL is optional and only adds reference bodies for checking |
| `preview-assembly.png` | The case alone, on the frame with the rear case, both from above, lid off, the cable openings, exploded |
| `preview-lid-and-bottom.png` | The lid's exhaust grille seen from the frame corner, and the bottom from both sides |
| `preview-idler-corner.png` | The bevelled corner by the Y idler: on the frame from the front and from above, and alone |
| `LICENSE` | CC BY-NC-SA 4.0 |

## Where the shapes come from

A remix of Squirrelbrain's **RatRig V-Minion Electronics Enclosure**
(https://www.printables.com/model/303376-ratrig-v-minion-electronics-enclosure), licence **CC BY-NC-SA 4.0**, so
this folder carries the same licence, not the repository's GPL-3.0. His parts are not included: get the
`Pi4_MOUNT` and the `CASE_CABLE_PASSTHROUGH` baffle from his page. Nothing of his mesh is copied; these were
measured from his parts and redrawn:

- The section: 60 mm tall, split at 29.16 mm, 5 mm walls, 4 mm floor, 3 mm lid, a 12.17 mm chamfer along the
  lid's Pi-side edge and a 14.67 mm one under it.
- The bevels at the baffle end, taken as planes from his parts: an 11.17 mm bevel on the corner beside the Pi
  face, the two sloping facets that join it to the Pi side's chamfers, a 4.5 mm chamfer along the end's top edge
  and a 9.5 mm one under it.
- The corner at the other end of the Pi face, by the Y idler: the same bevel and two facets, mirrored about the
  Pi opening, so the face ends alike on both sides with 1.4 mm of face beside the opening. The bevel comes out
  3.17 mm deep. His own corner there has 4.67 mm, which does not fit here: the end wall stands 6 mm in for the
  idler, and 4.67 mm would cut into the opening.
- His lid's 13 vent slots are left out on purpose, so the lid chamfer is plain: see Air, below.
- The Pi opening: his mount's wall is 114.3 × 23.4 mm; it stands on a ledge 20.5 mm up, under the lid's edge at
  44.2 mm, with 0.3 mm of clearance round it.
- The cut round the corner bracket: above the seam his lid steps round the cast bracket (8 mm clear of each
  leg, a diagonal along its web); below the seam the corner is square. The same outline is used here, mirrored.
  The triangle over the square corner is open, as his: the bracket sits in it. (A simplified solid model of the
  bracket overlaps this outline by the same amount as his own lid does.)
- The cable baffle seat: his `CASE_CABLE_PASSTHROUGH` (the square-to-round piece, 38 mm flange, four M3 on
  32 × 32 mm), 37 mm from the Pi face, on M3x5x4 heat-set inserts as his. The seat is his: a rim 1.5 mm proud
  with a sloped outer edge, a recess 1.5 mm into the wall cut to the flange's keyed outline (notched on all four sides) with 0.3 mm round it, a
  22 mm hole flared to 28 inside, and a wall 5.5 mm thick behind it. His part sits flush with the rim.
- The cable opening toward the other case: his lid has a 16 mm slot in its cross-piece wall, open from the seam
  up, with an 8 mm half-round notched into the lid, 47.5 to 63.5 mm out from the bed extrusion. On kevin the Y
  cable chain feeds into it. This case has the mirror of it, so the two openings face each other across the
  30 mm cross piece (the owner, 2026-12-25: UART and USB run between the cases through them).

## How it sits on the frame

His rear case bolts to the rear face of the cross piece and to the bed extrusion, with the Pi wall facing the back
of the printer and the cable baffle facing outward. This case is the mirror image: it bolts to the **front** face of the
cross piece and to the bed extrusion, the Pi's side ports face the **front** of the printer, and the baffle faces
outward. Because the mount itself cannot be mirrored, it goes in the other way up: tray down, Pi board above it
with its components facing the tray. Its USB and Ethernet sockets then point at the baffle, as in the rear case.

The other way up was considered and turned down (the owner, 2026-12-25). It would put the GPIO header on top,
but the USB sockets would face the bed-extrusion wall 21 to 27 mm away, too close for a straight plug, and the
GPIO connectors would stand 0.5 mm under the fan.

The frame was measured from his full machine model, "RatRig_V-Minion with SB Mods 301223.step"
(https://www.printables.com/model/310673-ratrig_v-minion-with-sb-mods), which has his Z Drive V2 and drag chains,
as kevin does; `docs/frame-geometry.md` has the whole list. Measured from the bed extrusion's side face outward (X) and from the cross piece's front face
forward (Y), in mm:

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

Checked in the model: no contact with any of these (1 mm or more to each), the Pi module lowers straight in, the
lid lifts straight off, and his baffle seats flush.

The case is his length. That leaves 29 mm between the Pi's USB sockets and the end wall, as in his: a plug goes
straight in through the baffle, but a straight USB plug on a cable that came in through the half-moon cannot turn
round in that space. A version 12.5 mm longer was drawn for that and dropped (the owner, 2026-12-25).

Two of kevin's parts are not in that model, so this case has **not** been checked against them: the Y drag chain
(Squirrelbrain's Y-axis chain on 6d6178's fixed frame mount, Printables 155232 and 445573) and the spool holder
(DJ_Designs' front-mounted one, Printables 548546), which is on the same side of the printer as this case. The
owner's plan is to work the spool holder round the case (2026-12-25).

## Inside

- **Pi module.** Lower the mount, with the Pi on it, into the bottom: its wall sits in the V of the opening and its
  tray rests on the ledge and on two posts. The lid's edge closes over the wall, and a pocket in it holds the
  mount's key lip, so the module cannot slide once the lid is on. With the lid off nothing but its weight holds it;
  a fence behind each post stops it being pushed inward when a plug goes into a side port. His mount's screw boss
  is not used: turned over, it sits where only a screw from outside the lid could reach it.
- **GPIO.** The header points down beside the tray. Plug its wires before lowering the module in.
- **Relay.** HiLetgo 10 A module on its 45 × 20 mm M3 pattern, on 6 mm posts with nut slots, along the
  cross-piece wall. It switches 24 V DC, so there is no divider.
- **Cables.** Wires from the rear case and the Y chain come in through the half-moon and drop to the floor beside
  the relay bay, clear of the relay. The baffle opening on the outward end is in line with the Pi's USB sockets.
  A flat notch at the seam beside it takes the DSI ribbon.
- **Air.** A 40 × 40 × 10 mm exhaust fan (5 V, off the Pi's supply; the owner, 2026-12-25) hangs under a honeycomb
  grille in the lid at the back, over the relay (19 mm above it). Air comes in through the honeycomb in the floor
  (51 cells, about 1,100 mm² open), which is under the Pi's processor. It rises through the holes in the mount's
  tray onto the Pi's component side, which faces down, then crosses to the back and leaves through the fan. In
  his model the floor is 16.5 mm above the table, on the printer's rubber feet.
  The lid has no vent slots. Slots over the Pi, as on his lid, would let air run along under the lid, over the
  back of the board, straight to the fan (the owner, 2026-12-25). The fan grille, about 410 mm² open, is the
  narrowest opening in the path. The half-moon cable opening is near the fan, so some air comes in there without
  crossing the Pi; the cables through it fill part of it. The grille is the same as the rear case's intake.
- **Which half carries which wall.** The two frame-side walls are full height on the bottom only where they are
  plain: past the half-moon on the cross-piece side and up to the idler on the bed-extrusion side, each stopping
  short of the frame-bolt hole in the upper slot. The rest hangs from the lid, as on his.

## Hardware

- 3 × M5 screws, about 10 mm, and T-nuts, all in the lower slots as his: one into the cross piece (X 41, his
  position), two into the bed extrusion (Y 23, his, and Y 70; his second is at 93, where the idler is). Heads are
  inside the case.
- 3 × M3×10 countersunk screws and 3 × M3 hex nuts for the lid (his has three screws too). The nuts slide into
  slots near the tops of three posts.
- 4 × M3×6 or ×8 screws and 4 × M3 hex nuts for the relay.
- Fan: a 5 V 4010 fan, 4 × M3×16 countersunk from above through the grille corners and the fan, hex nuts
  underneath.
- His `CASE_CABLE_PASSTHROUGH` baffle, 4 × M3x5x4 heat-set inserts and 4 × M3×8 screws.

## Print

PETG, no supports. The largest unsupported faces are the nut slots' ceilings and the tops of the bolt holes.

## Not done yet

- The arm for the screen, and with it the DSI ribbon's route and length.
- Logos (left out for now, the owner, 2026-12-25).
