"""Export the linked idler in its native axle-horizontal print pose."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import numpy as np
import trimesh

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from print_hold import export_held


def export(folder):
    source = Path(__file__).with_name("kevin-x-idler-9mm-18p8.sc")
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / source.with_suffix(".stl").name
    request = [{"command": "file.export", "params": {
        "bodies": ["x-idler-14mm-9mm"], "path": str(target.resolve()),
        "flat_faces": "compact", "curved_faces": "chord", "chord": .002}}]
    cli = shutil.which("solidcraft-cli") or "/Applications/SolidCraft.app/Contents/MacOS/solidcraft-cli"
    subprocess.run([cli, "run", "-", "--in", str(source), "--quiet", "--param-check", "strict"],
                   input=json.dumps(request), text=True, check=True)
    mesh = trimesh.load(target)
    if not mesh.is_volume or mesh.body_count != 1 or not np.allclose(
            mesh.bounds, [[-25.9, -15, 0], [23, 15, 25]], atol=.001, rtol=0):
        raise ValueError("Expected one closed housing on its flat end")
    export_held(mesh, target)
    print(target.name, "SHA-256", hashlib.sha256(target.read_bytes()).hexdigest())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    export(parser.parse_args().out)
