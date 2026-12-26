# Camera mount on the Z riser

A strip that screws to the front face of the Z riser and holds an OV5640 strip camera upright, in its PanzerObserver
housing, so that the housing turns about its own long axis to face the bed.

![The mount on the riser, from the bed's side, and as printed](preview.png)

**Unprinted.** Checked in the model only.

## What was asked

The owner, 2026-12-26: a camera "kind of like" Biny's
[Webcam mount for V-minion](https://www.printables.com/model/763681-webcam-mount-for-v-minion), "same ov5640 camera
standard but maybe a different mount point, i was thinking the front side of the 3060 Z riser vertically pointing at the
bed".

Biny's page is a remix of Slidr's PanzerObserver (public domain on his page). The camera's board lies in a tray
(`Body_x1`) under a cover with the lens hole (`[a]_Cover_x1 OV5640 Ratrig`). Tray and cover turn together between two
lugs, on an M3 screw through each lug and each of the cover's ears into a heat-set insert in each end of the tray. His
mount bolts to the X motor cage. **Print his tray and cover from his page, unchanged.** This part replaces only his mount.

## The part

| | |
|---|---|
| Print file | `kevin-riser-camera-mount.stl`, 122.7 × 19.6 × 24.5 mm, 11.4 cm³ (about 14 g of PETG) |
| Prints | lying on the face that goes against the riser, lugs up. No supports: the one bridge is the top of the cable's window, 8.5 mm long, as on Biny's own lug |
| On the riser | two M6 × 12 into two T-nuts in one slot of the front face, 108.7 mm apart |
| Camera | two M3 × 8, one through each lug and ear into the tray's inserts |

Copied from Biny's mount, read from his file: the lugs' inside faces 82.7 mm apart (his cover is 82.5 long), lugs 4.0
thick and 19.6 wide, a 3.3 mm hole through each with a 6.5 mm counterbore 2.0 deep in its outer face, and a window
8.5 × 5.5 through one lug, between the hole and the plate, for the cable and its plug.

What differs from his, and why:

- **The axis stands 13.5 mm in front of the plate** (his: 10.0). The housing's corners turn on a 12.55 mm radius. Here it
  has to face along the plate, towards the bed, and a little past that, so it has the room to turn all the way round.
- **The window is 0.76 mm further from the hole**, which leaves 2.0 mm of plastic round the counterbore (his: 1.3).
- **The plate is a strip on one T-slot**, with its two M6 screws beyond the lugs. The housing does not pass over them, and
  they can be reached with the camera fitted, so the mount can be slid up or down the slot without taking it apart.

## Where it goes

The riser's front face is 60 mm wide and has two slots: 15 mm and 45 mm from the edge nearer the bed. The mount is drawn
on the nearer one, with its lower end 2 mm above the corner plate. It can stand at any height on either slot.

As drawn, cable end down:

- the lens is 53.7 mm above the bed's surface;
- turned 18° back from square to the riser it looks at the bed under the nozzle, 142 mm away and 21° below level;
- the bed's near edge on the nozzle line is 41° back and 41° below level, 62 mm away;
- the top of the print space is 42° above level.

The housing turns only about the upright axis. It cannot tilt down, so the view is level, and how much of the bed it
takes in depends on the lens. A picture with a 100° lens assumed was made in the owner's CAD model; it is not in this
repository because it shows Squirrelbrain's machine.

## Putting it on

1. Press the two inserts into the tray, fit the camera, close the cover (Biny's page).
2. Slide two M6 T-nuts into the slot. Screw the mount on loosely with two M6 × 12.
3. Put the housing between the lugs, cable end at the lug with the window, and pass the cable through the window.
4. An M3 × 8 through each lug and ear into the tray. Turn the housing to the bed, tighten the two M3.
5. Set the height, tighten the two M6.

## Checked

[`tools/checks/riser_camera_mount.py`](../../tools/checks/riser_camera_mount.py), results in
[`tools/checks/results/2026-12-26-riser-camera-mount.txt`](../../tools/checks/results/2026-12-26-riser-camera-mount.txt):

- one closed body; as printed, 36.6 mm² of flat overhang, of which the window's top is 34.0;
- 2.0 mm of plastic round both counterbores and both 3.3 mm holes, 3.0 mm round both M6 holes;
- shares no volume with the riser, the corner plate and its screw heads, the front case, the Z cap;
- Biny's cover and tray, turned through 360° in 5° steps, share no volume with the mount, the M6 heads or the riser;
- nothing that moves comes to it: the bed reaches X 77.5 and the toolhead stays behind the riser's front face.

## Not known

- **Where kevin's spool holder sits on this face.** It is DJ_Designs' front-mounted holder; the machine model has
  Squirrelbrain's own arm instead, at Z 158 to 198, and the mount as drawn runs through that. The mount needs 123 mm of
  free slot.
- **Which slot the LED strip is in.** If it is this one, use the other; the camera is then 30 mm further from the bed.
- **The lens.** Biny's page says to choose a wide one.
- Nothing is printed. The fit of his cover between these lugs (0.1 mm each end, as in his mount) is his number.
