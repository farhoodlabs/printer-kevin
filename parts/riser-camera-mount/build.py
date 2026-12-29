"""Export the native SolidCraft mount. The CAD file owns all the geometry."""
from pathlib import Path
import argparse
import hashlib
import shutil
import subprocess
import sys
import trimesh

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from print_hold import export_held


def export(out):
    out.mkdir(parents=True, exist_ok=True)
    source = Path(__file__).with_name('kevin-riser-camera-mount.sc')
    cli = shutil.which('solidcraft-cli') or '/Applications/SolidCraft.app/Contents/MacOS/solidcraft-cli'
    raw = out / 'assembled-riser-camera-mount.stl'
    subprocess.run([cli, 'run', '--in', str(source), '--out', str(raw), '--quiet',
                    '--chord', '0.004', '--flat-faces', 'compact', '--curved-faces', 'chord'],
                   check=True)
    mount = trimesh.load(raw)
    if not mount.is_volume or mount.body_count != 1:
        raise ValueError('Expected one closed mount from SolidCraft')
    export_held(mount, raw)
    # Proper rotation (X,Y,Z) -> (Z,X,Y) puts the riser side on the bed.
    mount.vertices = mount.vertices[:, [2, 0, 1]]
    mount.apply_translation(-mount.bounds[0])
    target = out / 'kevin-riser-camera-mount.stl'
    export_held(mount, target)
    print('Print extents (mm)', mount.extents.round(3), 'volume (mm³)', round(mount.volume, 2))
    print('Print SHA-256', hashlib.sha256(target.read_bytes()).hexdigest())


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out', type=Path)
    export(parser.parse_args().out)
