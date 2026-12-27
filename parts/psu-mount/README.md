# Power supply mount

Two end brackets for kevin's Mean Well UHP-350, which hangs beside the bed extrusion on the side away from the front
case. They hold it 15 mm further out and 15 mm higher than Aldoale's supports do, and they take all of Aldoale's
covers unchanged: the front cover over the DC end, and the back cover with its IEC support and side door over the
mains end. Drawn 2026-12-26. **Unprinted.** Checked in the model only.

The owner (2026-12-26), in the order it was said:

1. The supply hangs really low. Move it 15 mm away from the Y axis and 15 mm up, keep it clear of the Y carriage
   and the accelerometer on it, and make the front cap match the Y idler beside it.
2. "Copy the exact same shape minus the logo and any unnecessary screw holes", even if it is bigger than it
   needs to be.
3. 15 mm between the cap and the idler, for the accelerometer and its wire. Fill the unused side holes and the
   idler's cutouts. Build the camera's mount into the cap.
4. Not as one piece ("gross", and its printability "criminal"): make the arm removable, and no supports.
5. "remove the old camera mount off the front of the uhp350, cleanup unnecesary holes!"
6. "why is the block in front of that uhp350 so chonky? it doesnt' have to be that wide if on reason for it to be".
7. "you didn't use any of the front (dc) part of aldoales mount why? it would be better to combine from what im'
   seeing. also the outside contour on that front block for the uhp350 is lazy bullshit now".

Points 1 to 6 produced a front cap in the Y idler's shape, a camera arm on it, and then a narrower cap with a flat
outer side. Point 7 ends all of that: **the cap is gone.** Aldoale's own front cover had never been tried on the new
bracket. It fits, and it does the job better than the cap did (see "The front, and what was wrong with the cap").
The cap and the arm are in the repository's history.

| File | What | As printed |
|---|---|---|
| `kevin-psu-bracket-front.stl` | Front bracket | rear end on the bed, 47 × 63.8 × 36 mm |
| `kevin-psu-bracket-rear.stl` | Rear bracket | front end on the bed, 47 × 63.8 × 25 mm |
| `ratrig-y_idler.stl` | Rat Rig's `PP000044-y_idler_V01_20230628.stl`, unchanged. Not a part of the mount: the checks test the brackets and his front cover against it | |
| `preview.png` | From the front and from the supply's side with his covers as boxes, the same without them, and the front bracket's nut slots |
| `build.py` | Draws them: `build.py outdir ratrig-y_idler.stl` (needs `manifold3d`, `shapely`, `trimesh`) |

![preview](preview.png)

## What they replace, and what stays

kevin's supply sits in Aldoale's "UHP-350 Power supply for RatRing V-Minion Slim Support"
([Printables 298752](https://www.printables.com/model/298752-uhp-350-power-supply-for-ratring-v-minion-slim-sup),
CC BY-ND). That licence does not let a changed copy be passed on, so the brackets are drawn from scratch and none of
his files are here.

- **Replaced:** his `Front support` and `Back support`.
- **Kept, printed from his page unchanged:** `Front Cover` (or the one with the logo), `Back cover`, `IEC support`,
  `Side door`.

These brackets are his supports' places along the extrusion and his plate lengths, moved out and up. Kept from his
supports, measured from his files, so that the hardware on the machine and his covers carry over:

- two M6 per bracket into the extrusion's two side slots, through a plate 6 mm thick, the pairs 184 mm apart;
- four M3 for the supply, through a plate 5 mm thick and 62 mm tall, 46.4 mm apart (how they hold is below: the
  supply has no threads);
- the plate on the supply ends level with each end of the supply. At the front that is 11 mm beyond the bracket's
  body, as on his front support;
- two 2.8 mm holes in each of those plate ends, 30 mm apart, for the long screws of his covers.

## Where the supply ends up

| | Now, on his supports | On these |
|---|---|---|
| From the extrusion's side face to the supply | 32 mm | 47 mm |
| Supply's underside, from the extrusions' underside | 10.2 mm below | 4.8 mm above |
| Supply's top | 51.8 mm | 66.8 mm |
| Lowest point of the mount | 10.5 mm below | 1.7 mm above (his back cover) |
| Highest point | 52 mm | 69.9 mm (his back cover; his front cover 68.9, the idler 66.5) |
| Along the extrusion | front end 11 mm in front of the idler's rear face | the same |

The "now" column is my reading of his supports: the plate on the extrusion stands inside the Y belt with its top
0.4 mm under the belt's lower run, which fixes its height. It agrees with the supply hanging 6 mm above the table on
his 16.5 mm feet.

While the cap stood in front of the supply, the supply was drawn 11.3 mm further back along the extrusion to make
room for it. That is undone: the supply stays where it is today along the extrusion, and so do its leads.

## The front, and what was wrong with the cap

His front cover is a sleeve. Placed on the new bracket
([`tools/checks/psu_front_cover.py`](../../tools/checks/psu_front_cover.py)):

- it shares no volume with the bracket, the supply, the idler, the extrusion or the belt;
- it covers the supply's last 36 mm, **with the DC terminal screws under it**, and the end of the bracket's plate;
- its two holes line up with the two holes in the plate's end;
- it leaves 19.2 mm in front of the supply's end for the leads, shut on the outer side, top, bottom and front, with
  an opening low in the side towards the idler. A bundle 9 × 9 mm (four 4.5 mm leads) goes out through it, down in
  the gap beside the idler and under the idler to the front case. The opening is about 9.7 mm tall at its
  narrowest;
- it stands 19.6 mm from the idler (15 were asked for), and its front face is 15.8 mm behind the idler's.

The cap, against that:

| | The cap | His front cover |
|---|---|---|
| Plastic | 113 cm³, then 84 | 24 cm³ |
| DC terminal screws | open, beside the cap | covered |
| The leads' space | a chamber that was open at the top over 6.3 × 17.5 mm until 2026-12-26 | shut, with one way out |
| Matches the back cover | no | yes |
| Outer side | the idler's cheek, then a flat cut | his own |

The flat cut was the wrong answer to "so chonky": it took the width off without giving the side a shape. The right
answer was not to shape it but to ask what the block was for.

## The rear, the mains end

Unchanged from his mount: his back cover over the supply's rear end and its mains terminals, his IEC support (the
plate the mains inlet snaps into) on the cover's rear end, his side door in the cover's outer side. Checked on the
new rear bracket ([`tools/checks/psu_back_cover.py`](../../tools/checks/psu_back_cover.py)): no overlap with the
bracket, the supply, the Y motor or its cage; his two long screws line up with the two holes in the plate's end;
70.6 mm inside the cover between the terminals and the inlet's plate; the plate's rear face is 11.5 mm short of the
Y motor cage's rear end. His files are exported pulled apart along the supply; the two scripts say by how much.

## Clearances

Frame, belt and carriage are from Squirrelbrain's machine model, not from kevin.

- **Accelerometer and its wire.** A lane 15 mm wide, 22.2 to 37.2 mm out from the extrusion's side face, runs from
  the idler's front to the supply's rear end: nothing of the brackets, the supply or his front cover is in it above
  33 mm from the extrusions' underside. Below that each bracket's two ribs cross it. I do not know where on the
  carriage the accelerometer sits or how far down it hangs.
- **Y belt.** It runs 6.7 to 15.7 mm out from the extrusion, lower run at about 51.4 mm. The brackets pass under
  it: under the belt nothing of theirs is higher than 33 mm. The plate on the extrusion stands inside the belt,
  as his does.
- **Carriage.** Its belt clamp reaches 31.5 mm out from the extrusion and down to 54.7 mm. The plate on the
  extrusion ends 2.6 mm under it, as on his supports. The supply starts 47 mm out. His front cover's nearest moving
  part, through the whole Y travel, is a belt clamp screw 10.4 mm away.
- **Bed.** 26 mm above the supply's top, 23 mm above his covers. The supply's outer face is 1.5 mm outside the
  bed's edge, his front cover's 3.7 mm, his back cover's 7.3 mm.

## How it goes together

1. Brackets onto the extrusion, each with its two M6 and the T-nuts already there. A straight hex key reaches
   each head through a 7 mm hole in the plate on the supply's side.
2. The supply onto the brackets: a hex nut into each of the four slots in the plates' ends, then four **M3×8**
   from the supply's cover side, through its slots. See "How the supply is held".
3. Or the other way round: brackets on the supply first, then the M6 with a 5 mm L-key between the plates.
4. The leads onto the terminals at both ends.
5. His covers, as on his mount: each slides over its end of the supply and takes two long M3 into the end of the
   plate. Both pairs of the supply's screws are under the covers, so they go in first.

## How the supply is held

From [Mean Well's drawing](https://www.meanwell.com/Upload/PDF/UHP-350%28R%29/UHP-350-spec.pdf) (page 5), read
on 2026-12-26 after the audit asked (issue #24): the supply's four mountings are **open 3.3 mm slots** in its
base, 214 × 46.4 mm apart, 3 mm from each end and 7.8 mm from each side. They are not threaded. Mean Well mean a
screw to go in from the cover side into a threaded plate behind the base.

- **Nuts:** four plain M3 hex nuts, 2.4 mm thick. Each slides into a slot in the end of a plate, a corner
  leading, and sits on the screw's line with 2 mm of plastic between it and the supply and 2.4 mm behind it (a
  pad on the plate's back). It cannot turn or fall through. It can slide back out of the plate's end until its
  screw is started; his covers then stand in front of all four mouths. The self-locking nuts of his parts list are
  4 mm tall and do not fit.
- **Screws:** four **M3×8** socket heads from the supply's cover side, through its slots and the plate. M3×10
  also fits. **Not M3×12 or longer:** an M3×16, which his list gives, reaches 9.5 mm past the nut and into the
  lane kept clear for the accelerometer.
- **Order:** nuts in, the supply against the plates, screws from outside with a 2.5 mm hex key. Nothing has to
  be reached between the plates.

## The supply itself

Until 2026-12-26 the supply in every check was a box of its outside sizes. The owner asked why, and gave the go to
fetch Mean Well's own model (`UHP-350(201111).stp`, the "3D" file on
[their UHP-350(R) page](https://www.meanwell.com/webapp/product/search.aspx?prod=UHP-350(R)); stored inside
[`cad/kevin-printer.sc`](../../cad/)). Placed with its base on the plates and its DC end forward, which fixes the way up
([`tools/checks/psu_real_supply.py`](../../tools/checks/psu_real_supply.py)):

- it fills the box: 220 × 62 × 31.0. One body of the 19 stands 0.3 mm proud of the base's outer face, between the
  brackets, where nothing is;
- **the base is 2.0 mm thick**, as the screw lengths assumed;
- **the four mountings are open notches** 4.3 mm wide and 4.6 mm deep from each end, their middles 46.4 mm apart and
  7.8 mm from each edge. An M3 on each bracket's line, 3.0 mm from the supply's end, passes through its notch;
- the supply shares no volume with either bracket or with any of Aldoale's four covers. His front and back covers
  each stop against their end of the supply and touch it nowhere else;
- **the DC terminal block** fills the front end from 2.0 to 12.5 mm from the base's outer face, 56 mm of the
  supply's 62 mm height, 21.5 mm back from the end. The supply's own cover stops 12.5 mm short of each end, so the
  terminals are open until his covers are on;
- the mains terminal block is at the rear end, in the middle of the height.

## Print

PETG, no supports. Both brackets stand on an end, so every plate and rib is a wall; the round holes across them are
the only overhangs. The front bracket stands on its rear end, with the 11 mm of plate that runs beyond its body
uppermost.

## Not checked

- Nothing is printed.
- Where the accelerometer sits and how far down it hangs; kevin's own carriage and belt against the model's.
- kevin's own supply against Mean Well's model of it, and the room for an M3 head in each corner inside it.
- How the two long screws of his front cover are reached. Their line is clear through the cover and into the
  plate; I have not worked out his way to the heads.
- The leads kevin has: their size and their lugs. Four 4.5 mm leads pass his opening; thicker ones may not.

## Licence

The brackets and the script: GPL-3.0, as the rest of this repository's own work.

`ratrig-y_idler.stl` is Rat Rig's file, unchanged, under their licence, **CC BY-NC-SA 4.0**: see
`LICENSE-CC-BY-NC-SA-4.0`.
