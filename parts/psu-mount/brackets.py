"""Export the UHP-350 supports, sample and removable cap variants from SolidCraft."""
import json
from pathlib import Path
import shutil
import subprocess
import tempfile

import trimesh

ZP = (2.1, 64.1)
SLOT_Z = (15., 45.)
M3_Z = (9.9, 56.3)
XP = -77.
YFRONT, YREAR = 91., -129.
# Extrusion plate start, M6 centre, PSU mounting hole, face meeting the cover.
FRONT = (55., 69.5, 88., YFRONT)
REAR = (-129., -114.5, -126., YREAR)


def solidcraft():
    cli = shutil.which('solidcraft-cli') or '/Applications/SolidCraft.app/Contents/MacOS/solidcraft-cli'
    if not Path(cli).is_file():
        raise SystemExit('The UHP supports require solidcraft-cli on PATH.')
    return cli


def caps():
    """Temporarily enable the two bosses and their pilots after exporting the plain cap."""
    source = Path(__file__).resolve().with_name('kevin-uhp350-cap.sc')
    with tempfile.TemporaryDirectory() as tmp:
        paths = [Path(tmp) / name for name in ('plain.stl', 'camera.stl')]
        commands = []
        for index, path in enumerate(paths):
            if index:
                for z in (43, 55):
                    for feature in ('Boss', 'Pilot'):
                        commands.append({'command': 'timeline.suppress', 'params': {
                            'feature': f'UHP camera | {feature} Z{z}', 'suppressed': False}})
            commands.append({'command': 'file.export', 'params': {
                'bodies': ['uhp-one-piece-cap'], 'path': str(path), 'chord': .004,
                'flat_faces': 'compact', 'curved_faces': 'chord'}})
        subprocess.run([solidcraft(), 'run', '-', '--in', str(source), '--quiet'],
                       input=json.dumps(commands), text=True, check=True)
        return tuple(trimesh.load(path) for path in paths)


def brackets():
    cli = solidcraft()
    source = Path(__file__).resolve().with_name('kevin-uhp350-reinforced.sc')
    # Work on a temporary copy in the CLI. The sample comes from the actual upper seat.
    with tempfile.TemporaryDirectory() as tmp:
        paths = [Path(tmp)/(name+'.stl') for name in ('front', 'rear', 'sample')]
        commands = []
        for path, side in zip(paths, ('front', 'rear', 'front')):
            if path.stem == 'sample':
                commands.append({'command': 'timeline.suppress', 'params': {
                    'feature': 'UHP sample - front upper seat', 'suppressed': False}})
            commands.append({'command': 'file.export', 'params': {
                'bodies': ['psu-bracket-'+side], 'path': str(path), 'chord': 0.004,
                'flat_faces': 'compact', 'curved_faces': 'chord'}})
        subprocess.run([cli, 'run', '-', '--in', str(source), '--quiet'],
                       input=json.dumps(commands), text=True, check=True)
        return tuple(trimesh.load(path) for path in paths)
