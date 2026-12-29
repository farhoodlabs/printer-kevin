# X motor cage for a 9 mm belt, with the chain base's mount

> [!CAUTION]
> **PRINT HOLD — ALL PARTS. DO NOT PRINT.** [Print and assembly checks](../README.md) are outstanding.

**HOLD** [`kevin-x-motor-cage-9mm.stl`](kevin-x-motor-cage-9mm.stl)

**Assembly blocked [#76](https://git.farh.net/farhoodlabs/printer-kevin/issues/76).**
The [installed cage](installed.png) intersects the X beam by 570.18 mm³, the MGN12 rail by
295.37 mm³ and the belt by 13.68 mm³. The chain base fits in this position.
Moving the cage 3 mm rearward clears the rail and belt but fouls both chain screws
and both square nuts. The beam seat also needs final alignment.

The proposed correction is to locate the cage from the beam, move the chain
mount holes and nut stops 3 mm forward within the cage and extend the flat pad.
Preserve the chain base. Verify the shaft, motor flange, pulley and hardware
before revisiting the slice. The cage STL is unchanged.
[Full printer](../x-idler-9mm/x-whole.png) · [Installed checks and slice](../../tools/checks/results/2026-12-29-x-drive.txt)

Dan Cernogorsky's 9 mm X motor cage with the two holes and two nut slots that Squirrelbrain's drag chain base
bolts to. Drawn 2026-12-26. **Not printed: everything below was checked in the model only.**

| File | What it is |
|---|---|
| `kevin-x-motor-cage-9mm.stl` | The cage, as it prints: rear face on the bed, 42 × 48 × 49 mm, as Dan's file |
| `x_motor_cage-9mm-dan-cernogorsky.stl` | The source: Dan's `x_motor_cage v1`, converted from his 3MF, unchanged |
| `build.py` | `python build.py <out-dir> x_motor_cage-9mm-dan-cernogorsky.stl` (numpy, trimesh, manifold3d) |
| `preview.png` | The mount with a nut going in, the chain base on it, and the cage as it prints |
| `LICENSE-CC-BY-NC-SA-4.0` | The licence this folder carries |

![the chain base's mount](preview.png)

## Why

kevin is getting a 9 mm belt on X (the owner, 2026-12-23), with Dan Cernogorsky's
[Ratrig V-Minion 9mm X Belt (Mod)](https://www.printables.com/model/297798-ratrig-v-minion-9mm-x-belt-mod):
a back plate and belt grabber for the toolhead, idlers, and this motor cage.

kevin also has Squirrelbrain's Z and X drag chains. Their base (his `ZX_BASE`) sits on top of the X motor cage
at the rear, on **his** motor cage: two M3×16 go down through the base into square M3 nuts that slide into the
cage from its rear face, the face the motor bolts to. Dan's cage has no holes and no nut slots there, so the base has nothing to bolt to.
The owner, 2026-12-26: "the 9mm motor block for X needs modification for the mount for the cable chain".

## What changed on Dan's cage

Three things, all at the top rear, each where Squirrelbrain's cage has it (read from his machine model):

- **Two 3.4 mm holes** down through the top deck, 16 mm apart, 4.6 mm in from the rear face, 9.7 mm deep.
- **Two slots for M3 square nuts** under them, open at the rear face: 5.8 mm wide, 3.0 mm tall, 7.5 mm deep.
  His are the same size. The motor's flange covers them once the motor is on.
- **A pad 0.5 mm thick** on the deck in front of the rear lip. His deck is level. Dan's, like Rat Rig's, drops
  0.5 mm in front of a 5 mm lip, and the two screws stand at the lip's front edge, so without the pad the base
  would rock on the lip as the screws go in.

Nothing else is touched, and nothing of Squirrelbrain's mesh is used: the holes and slots are numbers in
`build.py`.

## Hardware

What his chain base already uses: 2 × M3×16 cap screws and 2 × M3 square nuts (5.5 × 5.5 × 1.8 mm). Slide the
nuts in from the rear face **before the motor goes on**: its flange shuts the slots. Then the motor, then the
base.

## Chain joint in isolation

[`tools/checks/x_motor_cage.py`](../../tools/checks/x_motor_cage.py):

- Squirrelbrain's chain base itself, where his model has it, shares nothing with this cage and rests on its
  deck: about 150 mm² on the lip and 110 mm² on the pad.
- Each M3×16 goes down its hole with 1.7 mm to spare under its end.
- Each nut slides in from the rear, seats on the screw's line, and cannot turn, lift, move sideways or go
  further in.
- There is at least 1.5 mm of plastic round each nut slot.

## Print

The rear face sits on the bed. The 5.8 × 3 mm nut slots open on the bed and close 7.5 mm up.
Bambu Studio bridged the short direction at Z 7.8. The two screw holes lie level.
Faces flatter than 45° off the bed: 422 mm², against 349 mm²
on his cage as it comes.

## Not checked

- The motor flange and shaft in a corrected cage remain unverified.
- Squirrelbrain's X endstop plate bolts to the horn of his cage; Dan's horn is a different shape and the plate
  is left off. kevin homes X without a switch.
- The 9 mm drive pulley and full belt tracking with the [14 mm idler trial](../x-idler-9mm/).

## Licence

A remix of Dan Cernogorsky's cage, itself a remix of Rat Rig's V-Minion and of EVA 3, all **CC BY-NC-SA 4.0**:
share and adapt with credit, not for sale, under the same licence. See `LICENSE-CC-BY-NC-SA-4.0`.
