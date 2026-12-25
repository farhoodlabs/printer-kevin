# Logitech C920 / C930e adapter for a GoPro-style arm

A small adapter between a three-finger GoPro-style hinge and the 1/4"-20 tripod socket under a Logitech C920 or
C930e. kevin's camera arm ends in such a hinge, so the arm needs no change and keeps its tilt joint.
Drawn 2026-12-25. Original to this repository, GPL-3.0. **Not printed yet.**

| File | What it is |
|---|---|
| `c920-gopro-adapter.stl` | The adapter, as it prints: camera seat on the bed, fingers up, 18 × 22 × 30 mm |
| `build.py` | Source: `python build.py <out.stl>` (numpy, trimesh, manifold3d) |
| `preview.png` | As printed, and from below showing the bolt slot |

## How it works

- **Hinge end:** two fingers 2.9 mm thick with a 5.4 mm pivot hole. They slot into the 3.15 mm gaps of a
  three-finger hinge whose fingers are 14 mm wide; an M5 bolt and nut go through as on any GoPro mount.
- **Camera end:** an 18 × 22 mm seat with a 1/4"-20 × 1/2" hex bolt captured inside. The head slides in from the
  side through a T-slot, so it cannot turn, and 5 mm of thread stands out to screw into the camera. If the bolt
  bottoms out before the camera sits flat, put a washer under the camera.
- Use a real 1/4"-20 bolt. M6 looks close but has a different pitch and will damage the camera's thread.

Checked against the arm's model: no contact from straight out to 90° either way.

The arm itself is not in this repository; its licence is not known.

## Print

PETG, seat face down, fingers up, no supports. The only bridge is the 11.5 mm roof over the bolt head.
