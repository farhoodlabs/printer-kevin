"""Check the installed X ends against Kevin's actual gantry and routed belt.

Run separately from print-file equivalence. A collision exits 1 even if the
print meshes match perfectly. No adjustment of the installed placements.
"""
import argparse
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory

import manifold3d as md
import numpy as np
import trimesh

import solidcraft_design as design

GANTRY = {"beam": "2020 362 mm", "rail": "MGN12 rail 250mm", "belt": "x-belt-over-z"}
MOTOR = {
    "carrier": "x-camera-mount", "cage": "x-motor-cage-9mm", "chain": "ZX_BASE",
    "motor-face": '"Top"@occ[2/4/6/320/395/402/406]',
    "shaft": '"Shaft"@occ[2/4/6/320/395/402/409]',
    "chain-nut-1": "M3_SQNUT", "chain-nut-2": '"M3_SQNUT"@occ[2/432/457/469]',
    **{f"mount-{i}": f'"DIN 912 M5 10 mm"@occ[2/4/6/320/395/{i}]' for i in (396, 399, 415)},
}
IDLER = {
    "housing": "x-idler-14mm-9mm", "roller": "9 mm roller reference",
    "rear-shim": "Rear 0.5 mm shim", "front-shim": "Front 0.5 mm shim",
    "washer": "M5 head washer 1 mm", "axle": "M5x30 trial axle",
    **{f"mount-{i}": f'"DIN 912 M5 10 mm"@occ[2/4/6/320/357/{i}]' for i in (361, 362, 371)},
}
NUT = '"square_nut_M5_2020"@occ[2/4/6/320/357/372]'


def solid(path):
    mesh = trimesh.load(path, force="mesh")
    if not mesh.is_volume:
        raise ValueError(f"{path.stem} is not a closed volume")
    body = md.Manifold(md.Mesh(np.asarray(mesh.vertices, np.float32), np.asarray(mesh.faces, np.uint32)))
    if body.status() != md.Error.NoError or body.is_empty():
        raise ValueError(f"{path.stem} could not be converted to a solid")
    return body


def check(parts, left, right):
    a, b = parts[left], parts[right]
    common = a ^ b
    if common.status() != md.Error.NoError:
        raise ValueError(f"Intersection failed for {left} and {right}")
    shared = common.volume()
    if shared > .001:
        design.fault(f"{left} / {right} share {shared:.4f} mm³")
    elif left in ("cage", "housing") or (left, right) == ("axle", "beam"):
        print(f"  {left} / {right} gap {a.min_gap(b, 5):.4f} mm (search limit 5 mm)")


def check_rail_stop(cage):
    """The shifted motor can clear the rail even when the old lug is still present."""
    lo, hi = np.reshape(cage.bounding_box(), (2, 3))
    if not np.allclose(hi-lo, [42, 49, 42], atol=.002, rtol=0):
        design.fault(f"Expected installed 42 × 49 × 42 mm block, got {hi-lo}")
    # Sweep the former rail-stop tongue up from the edge of the 2020
    # seating surface. Simply flattening the top leaves an 8 × 3 mm lip.
    throat = md.Manifold.cube([8, 16, 12]).translate([152.267863, -66, 228.697316])
    intrusion = (cage ^ throat).volume()
    print(f"  Former rail stop above deck {hi[2]-239.697316:.4f} mm, lip in opening {intrusion:.4f} mm³")
    if abs(hi[2]-239.697316) > .002 or intrusion > .001:
        design.fault("Rail stop or its return remains on the X motor block")


def check_axle(parts):
    # The trial points along +Y. Bound the nut independently of the bolt length.
    nut = np.array(parts["slot-nut"].bounding_box()).reshape(2, 3)
    axle = np.array(parts["axle"].bounding_box()).reshape(2, 3)
    if np.linalg.norm((axle.mean(0) - nut.mean(0))[[0, 2]]) > .01:
        design.fault("Axle centre misses the slot nut")
    end = axle[1, 1]
    print(f"  Nut thickness {nut[1, 1]-nut[0, 1]:.3f} mm, tip beyond nut {end-nut[1, 1]:.3f} mm")
    if end < nut[1, 1]:
        design.fault("Axle does not span the nominal slot nut")
    # Measure along the axle separately from the radial clearance to the slot walls.
    a, b = 0., 5.
    for _ in range(16):
        move = (a + b) / 2
        if (parts["axle"].translate([0, move, 0]) ^ parts["beam"]).volume() > 1e-6:
            b = move
        else:
            a = move
    print(f"  Axial travel to beam core {a:.3f} mm (search limit 5 mm)")


def check_flanges(parts):
    """Check both rims and the measured cylinder independently of the CAD chord setting."""
    bounds = np.array(parts["roller"].bounding_box()).reshape(2, 3)
    centre = bounds.mean(0)
    vertices = np.asarray(parts["roller"].to_mesh().vert_properties)[:, :3]
    radius = np.linalg.norm((vertices - centre)[:, [0, 2]], axis=1)
    for y in bounds[:, 1]:
        rim = radius[np.abs(vertices[:, 1] - y) < .001]
        if abs(rim.max() - 8.9) > .004:
            design.fault("Idler flange differs from the measured Ø17.8 mm")
    if abs(bounds[1, 1] - bounds[0, 1] - 12.8) > .004:
        design.fault("Trial roller envelope differs from the 12.8 mm bearing width")
    # The convex envelope covers both flanges as well as the middle. The
    # 1024-sided gauge has <0.00005 mm chord error at the measured radius.
    def envelope(radius):
        # The installed axle runs along +Y.
        return md.Manifold.cylinder(12.8, radius, radius, 1024, center=True).rotate(
            [-90, 0, 0]).translate(centre)

    gauge = envelope(8.9)
    parts["insertion"] = md.Manifold.batch_hull([gauge, gauge.translate([36, 0, 0])])
    check(parts, "housing", "insertion")
    # Allow for the 0.004 mm chord used in the assembly export. Inflate the
    # envelope for every possible radial offset of a nominal M5 in the Ø5.3 bore.
    gap = parts["housing"].min_gap(parts["insertion"], 1.)
    radial_limit = envelope(8.9 + .15)
    offset_gap = parts["housing"].min_gap(radial_limit, 1.)
    print(f"  Ø17.8 flange with 0.15 mm radial displacement, minimum gap {offset_gap:.4f} mm")
    if gap < .495 or offset_gap < .345:
        design.fault("Insufficient flange clearance in the 18.8 mm throat")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("assembly", type=Path)
    parser.add_argument("--part", choices=("motor", "idler", "all"), default="all")
    args = parser.parse_args()
    names = GANTRY.copy()
    if args.part != "motor":
        names.update(IDLER)
        names["slot-nut"] = NUT
    if args.part != "idler":
        names.update(MOTOR)
    with TemporaryDirectory() as tmp:
        design.export_bodies(args.assembly.resolve(), Path(tmp), names)
        parts = {name: solid(Path(tmp) / f"{name}.stl") for name in names}
    if "housing" in parts:
        print("Idler trial, measured Ø17.8 flanges. Rolling contact and thread fit excluded.")
        for a, b in combinations(IDLER, 2):
            check(parts, a, b)
        for a in IDLER:
            for b in GANTRY:
                if (a, b) != ("roller", "belt"):
                    check(parts, a, b)
        check_flanges(parts)
        check_axle(parts)
    if "cage" in parts:
        print("Motor cage, chain base, motor face, shaft, nuts and beam screws. Replacement pulley excluded.")
        check_rail_stop(parts["cage"])
        for other in [*GANTRY, *MOTOR]:
            if other == "cage":
                continue
            check(parts, "cage", other)
        for seat in ("motor-face", "beam"):
            if parts["cage"].min_gap(parts[seat], 1) > .01:
                design.fault(f"Motor cage not seated on {seat}")
        # The X rail ends inboard of the shifted cage. The separate camera
        # carrier takes the original chain load and clamps to the lower slot.
        for other in (*GANTRY, *MOTOR):
            if other not in ("cage", "carrier"):
                check(parts, "carrier", other)
        for seat in ("beam", "chain"):
            if parts["carrier"].min_gap(parts[seat], 1) > .01:
                design.fault(f"XZ carrier not seated on {seat}")
        shaft = np.reshape(parts["shaft"].bounding_box(), (2, 3)).mean(axis=0)
        print(f"  X pulley shaft at X{shaft[0]:.3f}. Chain carried by camera bracket.")
        if abs(shaft[0] - 159.967863) > .01:
            design.fault("Shifted motor misses the Z axis")
    print(f"{design.faults} faults. Static geometry only. PRINT HOLD.")
    return int(bool(design.faults))


if __name__ == "__main__":
    raise SystemExit(main())
