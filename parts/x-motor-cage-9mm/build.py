"""Export Kevin's SolidCraft X motor cage, preserving the original build orientation."""
import argparse
import hashlib
import json
from pathlib import Path
import pickle
import shutil
import subprocess
import sys

import trimesh

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from print_hold import export_held


def export(out, original):
    if hashlib.sha256(original.read_bytes()).hexdigest() != 'd1efa7bc248280c04327675af1f9fe4724905860f22718bc3321c417bafe1494':
        raise ValueError("The original cage reference changed")
    source = Path(__file__).with_name("kevin-x-motor-cage-9mm.sc")
    out.mkdir(exist_ok=True, parents=True)
    raw = out / "kevin-x-motor-cage-9mm-4xM5.stl"
    request = [{"command": "file.export", "params": {
        "bodies": ["x-motor-cage-9mm"], "path": str(raw.resolve()),
        "flat_faces": "compact", "curved_faces": "chord", "chord": .004}}]
    cli = shutil.which("solidcraft-cli") or "/Applications/SolidCraft.app/Contents/MacOS/solidcraft-cli"
    subprocess.run([cli, "run", "-", "--in", str(source), "--quiet", "--param-check", "strict"],
                   input=json.dumps(request), text=True, check=True)
    cage = trimesh.load(raw)
    if not cage.is_volume or cage.body_count != 1:
        raise ValueError("Expected one closed motor cage")
    if max(abs(cage.extents - [42, 42, 49])) > .002:
        raise ValueError("Expected Kevin's 42 × 42 × 49 mm block without the raised rail stop")
    # The three-screw revision without the stop has the same bounding box.
    if abs(cage.volume - 43462.25) > 1:
        raise ValueError("Expected the restored upper wall with four M5 seats")
    # The shaft moves over Z while the original ZX_BASE stays on the new carrier.
    shift = 35.3
    place = (124.767863127 + shift, -95.975907252, 218.697316)
    mounted = cage.copy()
    mounted.vertices = mounted.vertices[:, [0, 2, 1]] * [-1, 1, 1] + place
    export_held(mounted, out / "assembled-x-motor-cage.stl")
    cage.apply_translation(-cage.bounds[0])
    export_held(cage, raw)
    # Retain the original attachment coordinates for the legacy fit check.
    ref = dict(CAGE_SHIFT=shift, SCREW_X=(116.767863, 132.767863), SCREW_Y=-91.340067,
               HOLE_D=3.4, HOLE_Z0=229.997316, NUT_W=5.8, NUT_Z=(232.197316, 235.197316),
               NUT_Y1=-88.440067, REAR_Y=-98.975907252, DECK_Z=239.697316,
               PAD_Y=(-93.975907, -86.475907), PLACE_T=place)
    (out / "ref.pkl").write_bytes(pickle.dumps(ref))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    parser.add_argument("original", type=Path)
    args = parser.parse_args()
    export(args.out, args.original)
