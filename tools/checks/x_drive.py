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
    **{f"nut-{i}": f'"square_nut_M5_2020"@occ[2/4/6/320/395/{i}]' for i in (397, 398, 400)},
    "mount-2063": '"DIN 912 M5 10 mm"@occ[2063]',
    "nut-2064": '"square_nut_M5_2020"@occ[2064]',
    "plate": "x_plate", "end": "X end cap",
    "cart": '"MGN15H carriage body"@occ[2/4/6/129/164/165]',
    **{f"plate-{i}": f'"DIN 912 M3 8 mm"@occ[2/4/6/320/{i}]' for i in (329, 336)},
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


def check_motor_deck(cage):
    """Compare both former chain mounts to the untouched portion of the upstream cage."""
    reference = Path(__file__).resolve().parents[2] / "parts/x-motor-cage-9mm/x_motor_cage-9mm-dan-cernogorsky.stl"
    source = solid(reference).transform([[-1, 0, 0, 160.067863127],
                                         [0, 0, 1, -95.975907252],
                                         [0, 1, 0, 218.697316]])
    # Include the full depth of the screw, slot mouth, buried nut seat and
    # raised pad. The opening between them is part of the original cage.
    for x in (152.067863127, 168.067863127):
        region = md.Manifold.cube([9.5, 13.4, 10.5]).translate([x - 4.75, -99.175907252, 229.697316])
        expected, actual = source ^ region, cage ^ region
        missing, extra = (expected - actual).volume(), (actual - expected).volume()
        print(f"  Former chain mount X{x:.3f}, void {missing:.4f} mm³, pad {extra:.4f} mm³")
        if expected.volume() < 1183 or missing > .02 or extra > .02:
            design.fault(f"Unexpected hole, pocket or pad in motor deck at X{x:.3f}")


def check_rail_stop(cage):
    """Several revisions have identical bounds. Test the restored wall too."""
    lo, hi = np.reshape(cage.bounding_box(), (2, 3))
    if not np.allclose(hi-lo, [42, 49, 42], atol=.002, rtol=0):
        design.fault(f"Expected installed 42 × 49 × 42 mm block, got {hi-lo}")
    # Sample across the old MGN recess, inside the corner bevel. Leave out
    # only the new stepped bore and the perpendicular motor screw channel.
    wall = md.Manifold.cube([17.5, 15.9, 10.98]).translate([144, -65.9, 228.707316])
    for z, r in [(228.69, 2.67), (233.18, 4.52)]:
        wall -= md.Manifold.cylinder(11.1, r, r, 128).translate([153.972747, -59.975907, z])
    access = md.Manifold.cylinder(25, 2.93, 2.93, 128).rotate([-90, 0, 0])
    wall -= access.translate([144.567863, -74, 234.197316])
    missing = (wall - cage).volume()
    print(f"  Projection above deck {hi[2]-239.697316:.4f} mm, missing upper wall {missing:.4f} mm³")
    if abs(hi[2]-239.697316) > .002 or missing > .001:
        design.fault("Rail stop present or full upper wall missing")
    driver = md.Manifold.cylinder(25, 2.88, 2.88, 128).rotate([-90, 0, 0])
    if (cage ^ driver.translate([144.567863, -74, 234.197316])).volume() > .001:
        design.fault("Motor screw access blocked by restored wall")


def check_motor_mounts(parts):
    """Test seats, entry through the open beam end and straight access before fitting the motor."""
    for screw, nut, x, side in [(2063, 2064, 153.972747, 1), (396, 398, 167.472747, 1),
                                (399, 400, 152.472747, -1), (415, 397, 167.472747, -1)]:
        bolt, slot = f"mount-{screw}", f"nut-{nut}"
        for name in (bolt, slot):
            check(parts, name, "beam")
            bounds = np.reshape(parts[name].bounding_box(), (2, 3))
            if not np.allclose(bounds.mean(0)[:2], [x, -59.975907], atol=.01, rtol=0):
                design.fault(f"{name} misses the specified mount axis")
        if parts[bolt].min_gap(parts["cage"], 1) > .01 or parts[slot].min_gap(parts["beam"], 1) > .01:
            design.fault(f"{bolt} head or {slot} is not seated")
        # The stepped profile must clear the two slot lips. A hull across
        # the shoulders would fill in the neck and misreport a collision.
        nut_body = parts[slot]
        start = nut_body.bounding_box()[0]
        length = parts["beam"].bounding_box()[3] - start + 12
        slide = nut_body.rotate([0, -90, 0]).project().extrude(length).rotate([0, 90, 0])
        parts["slide"] = slide.translate([start, 0, -.15 * side])
        for other in ("beam", "cage"):
            check(parts, "slide", other)
        def gauge(offset, length, radius):
            z = 218.697316 + side * offset
            return md.Manifold.cylinder(length, radius, radius, 96).translate(
                [x, -59.975907, z if side > 0 else z - length])

        # The three original screw axes sit 0.095 mm off the bore centers.
        allowance = 0 if screw == 2063 else .10
        clearance = gauge(10, 11, 2.63 - allowance) + gauge(14.51, 6.5, 4.48 - allowance)
        land = gauge(10.01, 4.48, 4.48 - allowance) - gauge(10, 4.5, 2.67 + allowance)
        if (parts["cage"] ^ clearance).volume() > .001 or (land - parts["cage"]).volume() > .001:
            design.fault(f"{bolt} lacks the expected bore, recess or solid 4.5 mm seat")
        # Check insertion before tightening. The key envelope covers the
        # corners of a 4 mm hexagon plus 0.05 mm radial clearance.
        parts["head entry"] = gauge(14.51, 31, 4.26)
        parts["key"] = gauge(19.5, 60, 2.36)
        for other in (*GANTRY, *MOTOR):
            if other != bolt:
                check(parts, "head entry", other)
                check(parts, "key", other)
        print(f"  {bolt} with {slot} at X{x:.3f}, tip gap to beam {parts[bolt].min_gap(parts['beam'], 2):.3f} mm")
    for first, second in [("nut-2064", "nut-398"), ("nut-400", "nut-397")]:
        gap = parts[first].min_gap(parts[second], 10)
        print(f"  {first} to {second} gap {gap:.3f} mm")
        if gap < 3.49:
            design.fault("M5 slot nuts too close")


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
        check_motor_deck(parts["cage"])
        check_rail_stop(parts["cage"])
        check_motor_mounts(parts)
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
