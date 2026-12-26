# Power supply mount

Two end brackets and a front cap for kevin's Mean Well UHP-350, which hangs beside the bed extrusion on the side
away from the front case. Drawn 2026-12-26. **Unprinted.** Checked in the model only.

The owner (2026-12-26): the supply hangs really low; move it 15 mm away from the Y axis and 15 mm up, keep it
clear of the Y carriage and the accelerometer on it, and make the front cap match the Y idler beside it.

| File | What | As printed |
|---|---|---|
| `kevin-psu-bracket-front.stl` | Front bracket, with a tab for the cap's screws | rear end on the bed, 47 × 63.8 × 36 mm, 41 g |
| `kevin-psu-bracket-rear.stl` | Rear bracket | rear end on the bed, 47 × 63.8 × 25 mm, 35 g |
| `kevin-psu-front-cap.stl` | Front cap: Rat Rig's Y idler, mirrored, holes filled, slot widened | front face on the bed, as their idler prints, 57.2 × 66.5 × 48 mm |
| `ratrig-y_idler.stl` | Rat Rig's `PP000044-y_idler_V01_20230628.stl`, unchanged: what the cap is made from | |
| `preview.png` | The idler and the cap from the front, the pair, on the frame, from above, the cap's slot from behind |
| `build.py` | Draws them: `build.py outdir ratrig-y_idler.stl` (needs `manifold3d`, `shapely`, `trimesh`) |

![preview](preview.png)

## What they replace

kevin's supply sits in Aldoale's "UHP-350 Power supply for RatRing V-Minion Slim Support"
([Printables 298752](https://www.printables.com/model/298752-uhp-350-power-supply-for-ratring-v-minion-slim-sup),
CC BY-ND). That licence does not let a changed copy be passed on, so the brackets are drawn from scratch and his
files are not here. These take the place of his `Front support`, `Back support` and `Front Cover`.

Kept from his supports, measured from his files, so that the hardware on the machine carries over:

- two M6 per bracket into the extrusion's two side slots, through a plate 6 mm thick;
- four M3 into the supply, through a plate 5 mm thick and 62 mm tall, 46.4 mm apart and 3.2 mm from the supply's
  ends;
- that plate's outline and the two 2.8 mm holes in each plate's end, so his back cover, IEC support and side door
  should go on as before. **Not checked:** I have not seen those three files.

## Where the supply ends up

| | Now, on his supports | On these |
|---|---|---|
| From the extrusion's side face to the supply | 32 mm | 47 mm |
| Supply's underside, from the extrusions' underside | 10.2 mm below | 4.8 mm above |
| Supply's top | 51.8 mm | 66.8 mm |
| Lowest point of the mount | 10.5 mm below | level with it (the cap, as the idler) |
| Highest point | 52 mm | 66.8 mm (the supply; the cap and the idler are 66.5) |

The "now" column is my reading of his supports: the plate on the extrusion stands inside the Y belt with its top
0.4 mm under the belt's lower run, which fixes its height. It agrees with the supply hanging 6 mm above the table
on his 16.5 mm feet.

## Clearances

Frame, belt and carriage are from Squirrelbrain's machine model, not from kevin.

- **Y belt.** It runs 6.7 to 15.7 mm out from the extrusion, lower run at about 51.4 mm. The brackets pass under
  it: under the belt nothing of theirs is higher than 33 mm. The plate on the extrusion stands inside the belt,
  as his does.
- **Carriage.** Its belt clamp reaches 31.5 mm out from the extrusion and down to 54.7 mm; the carriage plate
  reaches 27 mm out at 76 mm. The supply now starts 47 mm out. The cap's thick cheek does stand under the
  clamp's path, 25 to 47 mm out, but it is 51 mm tall there, as the idler's, 3.7 mm under the clamp.
- **Bed.** 26 mm above the supply's top. The supply's outer face is 1.5 mm outside the bed's edge, the cap 6 mm.
- **Accelerometer on the carriage.** I do not know where it sits, so it is **not checked**. What is taken now:
  from 47 to 78 mm out from the extrusion's side face, everything up to 66.8 mm above the extrusions' underside
  along the supply's length; and the cap, from 25 to 83 mm out beside the idler, 51 mm tall at its rear and
  66.5 mm from 30 mm in front of the idler's rear face. Inside 31.5 mm out, where the carriage's clamp runs,
  nothing of the brackets is higher than 45 mm.

## How it goes together

1. Brackets onto the extrusion first, each with its two M6 and the T-nuts already there. A straight hex key
   reaches each head through a 7 mm hole in the plate on the supply's side.
2. The supply onto the brackets with its four M3 from between the plates, heads on the back of the 5 mm plate.
   There is 36 mm between the plates (21 mm on his), and the upper pair are above the ribs, in the open. A 2.5 mm
   L-key reaches all four.
3. Or the other way round: brackets on the supply first, then the M6 with a 5 mm L-key between the plates.
4. The cap slides on from the front, over the supply's end, until it meets the front bracket. 2 × M3×12 go in
   from behind, through a tab on the bracket into 2.8 mm holes in the cap (8 mm of thread, no nuts). A
   screwdriver reaches them along the gap between the supply and the extrusion, from behind the rear bracket.

The brackets slide along the slots, so the supply can go where it is now along the extrusion.

## Front cap

The owner, 2026-12-26: "copy the exact same shape minus the logo and any unnecessary screw holes", even if it is
bigger than it needs to be.

It is Rat Rig's Y idler itself: mirrored, so that the two stand as a pair with their thick sides toward each
other, 3.1 mm apart; the same height; front faces level. Changed from their part:

- the logo, the two M8 holes through the front, the four M6 holes through the cheeks and the nut end of the
  pulley bolt's hole are filled;
- the slot that takes the end of the 30 × 60 extrusion is widened to 31.7 mm for the supply, which is 31 × 62,
  and its thick cheek is cut back 5 mm over its rear 11.5 mm for the end of the bracket's plate;
- the hole on the side toward the idler is opened to 10.6 mm, because the head of the idler's pulley bolt
  stands 5 mm proud just there;
- two 2.8 mm holes in its rear face for its screws.

The belt slot and the pulley's pocket in its top are left as they are, empty. The supply's end stands 11 mm into
the slot, between the cheeks, as the extrusion does in the idler, and shows above them.

## Print

PETG, no supports. The brackets stand on their rear ends, so every plate and rib is a wall; the round holes
across them and the front bracket's tab, a 19 mm bridge between its two ribs, are the only overhangs. The cap
prints front face down, as their idler does, with less overhang than it (230 against 993 mm² flatter than 45°).

## Not checked

- Nothing is printed.
- The accelerometer on the carriage, and kevin's own carriage and belt against the model's.
- His back cover, IEC support and side door on the rear bracket.
- The supply's thread depth for the M3 screws: the plate is 5 mm as his, so the screws in use now fit.

## Licence

The brackets and the script: GPL-3.0, as the rest of this repository's own work.

The front cap is a remix of Rat Rig's `y_idler` (© Rat Rig), so the cap and the copy of their idler here are
under their licence, **CC BY-NC-SA 4.0**: see `LICENSE-CC-BY-NC-SA-4.0`.
