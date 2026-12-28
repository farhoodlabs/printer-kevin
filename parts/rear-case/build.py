"""Export Kevin's held rear case and three samples from SolidCraft.

Usage: python build.py OUT
The native part files use X rearward from the cross piece, Y out from the
bed extrusion. Build-frame geometry swaps X and Y for the assembly checks.
The case is a CC BY-NC-SA 4.0 remix of Squirrelbrain, Printables 303376.
"""
import json
from pathlib import Path
import pickle
import shutil
import subprocess
import sys
import tempfile

import numpy as np
import trimesh

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'tools'))
from print_hold import export_held

CLI = shutil.which('solidcraft-cli') or '/Applications/SolidCraft.app/Contents/MacOS/solidcraft-cli'
FANS = [29.85, 56.65, 83.45, 110.25]
OUT = Path(sys.argv[1]).resolve()
OUT.mkdir(parents=True, exist_ok=True)


def export_case(side, body, samples=()):
    source = HERE / f'kevin-rear-case-{side}.sc'
    with tempfile.TemporaryDirectory() as tmp:
        def export(name):
            return {'command': 'file.export', 'params': {
                'path': str(Path(tmp) / name), 'bodies': [body], 'chord': .004,
                'flat_faces': 'compact', 'curved_faces': 'chord'}}

        def suppress(feature, state):
            return {'command': 'timeline.suppress', 'params': {
                'feature': feature, 'suppressed': state}}

        commands = [export('case.stl')]
        for feature, filename in samples:
            commands.extend([suppress(feature, False), export(filename), suppress(feature, True)])
        subprocess.run([CLI, 'run', '-', '--in', str(source), '--quiet'],
                       input=json.dumps(commands), text=True, check=True)
        for _, filename in samples:
            sample = trimesh.load(Path(tmp)/filename)
            if not sample.is_volume or sample.body_count != 1:
                raise ValueError(f'Invalid sample {filename}')
            # The split post starts 20.4 mm above the bed. Preserve native XY.
            sample.apply_translation([0, 0, -sample.bounds[0, 2]])
            export_held(sample, OUT/filename)
        mesh = trimesh.load(Path(tmp)/'case.stl')
    if not mesh.is_volume or mesh.body_count != 1:
        raise ValueError(f'Invalid {side} shell')
    export_held(mesh, OUT / f'assembled-{side}.stl')
    frame = trimesh.Trimesh(mesh.vertices[:, [1, 0, 2]], mesh.faces[:, ::-1], process=False)
    export_held(frame, OUT / f'build-frame-{side}.stl')
    if side == 'top':
        mesh.apply_transform(trimesh.transformations.rotation_matrix(np.pi, [1, 0, 0]))
        mesh.apply_translation(-mesh.bounds[0])
    export_held(mesh, OUT / f'kevin-rear-case-{side}.stl')


if not Path(CLI).is_file():
    sys.exit('Install solidcraft-cli to export the rear case.')
export_case('bottom', 'rear-base', [
    ('SKR sample - one complete post', 'kevin-skr2-post-sample.stl'),
    ('Lid sample - split post', 'kevin-rear-lid-nut-sample.stl'),
    ('Fan sample - second 2510 pocket', 'kevin-2510-pocket-sample.stl')])
export_case('top', 'rear-shell')

# Reference envelopes only. Socket locations are estimates. No fan blade or wire model.
def envelope(lo, hi):
    return trimesh.creation.box(bounds=[lo, hi])


def row(xs, radius, y0, y1, z0, z1):
    return trimesh.util.concatenate([envelope([x-radius, y0, z0], [x+radius, y1, z1]) for x in xs])


sockets = [112.6, 90.9, 69.2, 47.5, 25.8]
occupied = sockets[:2] + sockets[3:]
ref = dict(pcb=envelope([14.33, 24.7, 9], [124, 109, 10.6]),
           fan=envelope([90, 21.5, 43], [130, 61.5, 53]),
           drivers=row(occupied, 7.65, 83.45, 103.85, 10.6, 23.2),
           sinks=row(occupied, 4.5, 89.4, 97.9, 23.2, 34.2),
           plugs=row(sockets, 6, 101.5, 108, 10.6, 21.6),
           fan25=row(FANS, 12.5, 117, 127, 17.7, 42.7))
with (OUT / 'ref.pkl').open('wb') as stream:
    pickle.dump(dict(ref=ref, L=138., W=136., BX=124., BY=109., ZB=9., FAN=(110., 41.5),
                     FAN_X=FANS, FAN_Z=30.2), stream)
