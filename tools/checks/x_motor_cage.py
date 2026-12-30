"""Verify the four-screw motor block and absence of the old XZ chain mounting features."""
import argparse
from pathlib import Path

import x_drive as drive


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("build", type=Path, help="Output directory from x-motor-cage-9mm/build.py")
    args = parser.parse_args()
    filename = Path(drive.design.PRINT_FILES["x-motor-cage-9mm"]).name
    printed = drive.solid(args.build / filename)
    mounted = printed.transform([[-1, 0, 0, 181.067863127],
                                 [0, 0, 1, -98.975907252],
                                 [0, 1, 0, 197.697316]])
    for label, body in [("Print mesh", mounted),
                        ("Assembly mesh", drive.solid(args.build / "assembled-x-motor-cage.stl"))]:
        print(label)
        drive.check_motor_deck(body)
        drive.check_rail_stop(body)
    print(f"{drive.design.faults} faults. For hardware clearances run x_drive.py on the assembly.")
    return int(bool(drive.design.faults))


if __name__ == "__main__":
    raise SystemExit(main())
