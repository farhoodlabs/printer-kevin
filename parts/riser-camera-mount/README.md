# Camera mount on the Z riser

> [!CAUTION]
> **PRINT HOLD — ALL PARTS. DO NOT PRINT.** [Print and assembly checks](../README.md) are outstanding.

**HOLD** [`kevin-riser-camera-mount.stl`](kevin-riser-camera-mount.stl)

A strip that screws to the front face of the Z riser and holds an OV5640 strip camera upright, in its PanzerObserver
housing, at the riser's corner nearer the bed. The housing turns about its own long axis to face the bed, and the whole
thing stays behind a spool hanging on the spool holder.

[![Camera installed on Kevin with the spool removed](on-kevin.png)](../../cad/kevin-printer.sc)

[Installed camera and both M6 holes](installed.png) · [Lower pivot and cable window](cable-window.png)

Only the spool is hidden in these views. The holder stays in place. The camera housing
is shown at 17°. The pivot screws, cable and connector are absent.

**Selected for this build.** Installation remains unverified. Check access with the spool and holder in [#54](https://git.farh.net/farhoodlabs/printer-kevin/issues/54).

## What was asked

The owner, 2026-12-26: a camera "kind of like" Biny's
[Webcam mount for V-minion](https://www.printables.com/model/763681-webcam-mount-for-v-minion), "same ov5640 camera
standard but maybe a different mount point, i was thinking the front side of the 3060 Z riser vertically pointing at the
bed".

Biny's page is a remix of Slidr's PanzerObserver (public domain on his page). The camera's board lies in a tray
(`Body_x1`) under a cover with the lens hole (`[a]_Cover_x1 OV5640 Ratrig`). Tray and cover turn together between two
lugs, on an M3 screw through each lug and each of the cover's ears into a heat-set insert in each end of the tray. His
mount bolts to the X motor cage. His original tray and cover are external references. This part replaces only his mount.

The owner, later the same day: the spool holder is DJ_Designs'
[front-mounted one](https://www.printables.com/model/548546-v-minion-spool-holder-front-mounted), and the LED strip is in
the riser's side slot facing the bed.

## Why it is this shape: the spool

Read from DJ_Designs' file, which is drawn in the same frame as the machine:

- his holder takes the front face's **other** slot, the one further from the bed, with two M6 20 mm apart. It covers the
  face from 32 mm in from the bed-side edge outwards;
- the spool hangs flat in front of the face, on two rods, centred 70 mm from the bed-side edge;
- its flange stops against a face of the holder **21.2 mm in front of the riser**.

A 200 mm spool therefore covers the slot nearer the bed for 83 mm above and below its own centre, wherever the holder
is set. The camera has to live in those 21.2 mm.

The first drawing of this part (PR #44) stood the housing in front of the plate. It reached 24.5 mm at the lugs and 30 mm
at the housing: a spool would have hit it. Now the housing stands **beside** the plate, at the riser's corner, with its
back to the plate and its lens along the face towards the bed. Lugs: 16.0 mm from the face. Housing: 16.9 mm at most.
That leaves 4.3 mm to a spool's flange.

## The part

| | |
|---|---|
| Print file | `kevin-riser-camera-mount.stl`, 122.7 × 33.8 × 16.0 mm, 11.9 cm³ (about 15 g of PETG) |
| Orientation reviewed | Riser face down, lugs up. The cable window spans 5.5 mm. The pivot recesses also have short bridges. |
| On the riser | two M6 × 12 into two T-nuts in the front face's slot nearer the bed, 108.7 mm apart |
| Camera | two M3 × 8, one through each lug and ear into the tray's inserts |

Copied from Biny's mount, read from his file: the lugs' inside faces 82.7 mm apart (his cover is 82.5 long), lugs 4.0
thick, a 3.3 mm hole through each with a 6.5 mm counterbore 2.0 deep in its outer face, and a window 8.5 × 5.5 through
one lug, behind the housing, for the cable and its plug.

What differs from his, and why:

- **The lugs reach sideways from the plate**, towards the bed, not forward. Nothing of the mount is in front of the
  housing.
- **The axis is 9.0 mm in front of the riser's face and 2.0 mm beyond its edge.** The housing is 15.8 mm across (his
  files). There it turns from square to the riser to 25° back with 1.1 mm to the riser, and it can go on to 43° back
  before it touches. It no longer turns all the way round, as the first drawing did.
- **The window is 0.76 mm further from the hole**, which leaves 2.0 mm of plastic round the counterbore (his: 1.3).
- **The plate is a strip on one T-slot**, with its two M6 screws beyond the lugs, where they can be reached with the
  camera fitted. The mount can be slid up or down the slot without taking it apart.

## Where it goes

The riser's front face is 60 mm wide and has two slots: 15 mm and 45 mm from the edge nearer the bed. The mount goes on
the nearer one; DJ_Designs' holder has the other. They are 7.2 mm apart even at the same height. The mount is drawn with
its lower end 2 mm above the corner plate, and can stand at any height.

The lugs and the housing reach 9 and 13 mm past the riser's edge towards the bed. Nothing that moves comes there: the
toolhead's nearest part stays 11 mm away, the bed 30 mm. The LED strip's slot is in the riser's side face, 10 mm behind
the housing.

As drawn, cable end down:

- the lens is 53.7 mm above the bed's surface, 11 mm past the riser's side face, so the riser is not in its view;
- turned 17° back from square to the riser it looks at the bed under the nozzle, 124 mm away and 24° below level;
- the bed's near edge on the nozzle line is 46° back and 51° below level, 44 mm away;
- the top of the print space is 46° above level;
- a spool's flange comes no nearer the lens's line than 56°.

This is 17 mm nearer the bed than the first drawing. The housing turns only about the upright axis. It cannot tilt down,
so the view is level, and how much of the bed it takes in depends on the lens.

## Putting it on

**Remove the spool before fitting or adjusting the mount.** A centred 200 mm flange can
block both M6 screws and the hex key, even though it clears the installed camera.
See [#54](https://git.farh.net/farhoodlabs/printer-kevin/issues/54).

Proposed order for the fit check, pending real hardware.

1. Check that one end of the camera cable can pass through the 8.5 × 5.5 mm window,
   including the plug and strain relief. The 82.7 mm lug spacing leaves only 0.1 mm
   per end around the nominal 82.5 mm cover. Measure the actual cover.
2. Fit the two tray inserts and route the cable through the lower lug before closing the housing.
3. Fit the camera to the loose mount on the bench. Start an M3 × 8 through each lug and
   ear into the tray. Set the angle before mounting. At the modeled height, a long
   straight key approaching the lower pivot from below hits the front lid.
4. Install the two M6 T-nuts in the nearer riser slot. Secure the assembled mount with
   two M6 × 12 screws, lugs toward the bed. Check cable slack before refitting the spool.
5. Refit the spool and check that it turns freely. To service the lower pivot with a
   long key, remove the spool and undo the two accessible M6 screws first.

## Checked

The [December 29 review](../../tools/checks/results/2026-12-29-camera-fit.txt)
compares the print surfaces with the installed body, checks both driver approaches
and records the Bambu Studio slice. Physical connector fit and pivot clearance remain open.

[`tools/checks/riser_camera_mount.py`](../../tools/checks/riser_camera_mount.py), results in
[`tools/checks/results/2026-12-26-riser-camera-mount.txt`](../../tools/checks/results/2026-12-26-riser-camera-mount.txt):

- one closed body; as printed, 24.6 mm² of flat overhang, of which the window's top is 22.0;
- 2.0 mm of plastic round both counterbores, both 3.3 mm holes and the window, 3.0 mm round both M6 holes;
- shares no volume with the riser, the corner plate and its screw heads, the front case, the Z cap;
- mount, M6 heads and housing share no volume with a spool at any height, or with DJ_Designs' holder at the mount's own
  height;
- Biny's cover and tray, turned from 0° to 25° in 1° steps, share no volume with the mount, the M6 heads or the riser;
- mount and housing share no volume with the toolhead's parts at the carriage's X limit, taken at every height, or with
  the bed.

## Not known

- **How high the spool holder sits.** It does not matter to the fit, which holds at any height. The picture draws it
  where a camera picture of 25 December puts the spool.
- **The spool.** 200 mm across is assumed. The 4.3 mm to its flange is to a flat flange hard against the holder; a
  warped one has less.
- **The LED strip's holder and diffuser.** Only the slot was measured, not what stands out of it.
- **The lens.** Biny's page says to choose a wide one.
- Nothing is printed. The fit of his cover between these lugs (0.1 mm each end, as in his mount) is his number.
