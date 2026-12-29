"""Export the UHP-350 supports, sample and removable caps from SolidCraft."""
import json
from pathlib import Path
import shutil
import subprocess
import tempfile

import trimesh

ZP = (2.1, 64.1)
SLOT_Z = (15., 45.)
M3_Z = (9.9, 56.3)
# SolidCraft sources share the original joint datum X = -77. Mount the
# entire module on the frame without changing the cap or sample print meshes.
PSU_GAP = 50.
XP = -30. - PSU_GAP
CAD_TO_FRAME_X = XP - (-77.)
YFRONT, YREAR = 91., -129.
# Extrusion plate start, M5 centre, PSU mounting hole, face meeting the cover.
FRONT = (55., 69.5, 88., YFRONT)
REAR = (-129., -114.5, -126., YREAR)


def print_filename(name):
    """Keep the M5 arms distinct from older Ø6.4 mm exports in slicer history."""
    suffix = '-M5' if name in ('bracket-front', 'bracket-rear') else ''
    return f'kevin-psu-{name}{suffix}.stl'


def solidcraft():
    cli = shutil.which('solidcraft-cli') or '/Applications/SolidCraft.app/Contents/MacOS/solidcraft-cli'
    if not Path(cli).is_file():
        raise SystemExit('The UHP supports require solidcraft-cli on PATH.')
    return cli


def cap_mesh(rear=False, *, panel=False):
    """Export the one-piece shell from the saved design."""
    rear = rear or panel
    source = Path(__file__).resolve().with_name('kevin-uhp350-rear.sc' if rear else 'kevin-uhp350-cap.sc')
    body = 'uhp-rear-shell' if rear else 'uhp-one-piece-cap'
    if panel:
        body = 'iec-inlet-panel'
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / 'cap.stl'
        commands = [{'command': 'file.export', 'params': {
            'bodies': [body], 'path': str(path), 'chord': .004,
            'flat_faces': 'compact', 'curved_faces': 'chord'}}]
        subprocess.run([solidcraft(), 'run', '-', '--in', str(source), '--quiet'],
                       input=json.dumps(commands), text=True, check=True)
        return trimesh.load(path)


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
