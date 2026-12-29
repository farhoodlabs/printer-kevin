"""Export the linked SolidCraft camera bracket and both keyed housing halves."""
from pathlib import Path
import argparse
import hashlib
import json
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
    for part, body in [('kevin-riser-camera-mount', 'riser-camera-mount'),
                       ('kevin-ov5640-cover', 'panzer-cover-x1'),
                       ('kevin-ov5640-back', 'ov5640-back')]:
        source = source.with_name(part + '.sc')
        target = out / source.with_suffix('.stl').name
        commands = [
            {'command': 'body.print_faces', 'params': {}},
            {'command': 'file.export', 'params': {
                'bodies': [body], 'path': str(target.resolve()),
                'chord': .004, 'flat_faces': 'compact', 'curved_faces': 'chord',
                'lay_on_print_faces': True}},
        ]
        report = out / f'{body}-export.json'
        subprocess.run([cli, 'run', '-', '--in', str(source), '--quiet', '--param-check', 'strict',
                        '--results', '--json-out', str(report)], input=json.dumps(commands),
                       text=True, check=True)
        faces, result = json.loads(report.read_text())
        if not faces['all_set'] or result.get('print_faces') != [body]:
            raise ValueError(f'Expected the OV5640 {body} on its marked print face')
        mesh = trimesh.load(target)
        if not mesh.is_volume or mesh.body_count != 1 or abs(mesh.bounds[0, 2]) > .001:
            raise ValueError('Expected one closed body on the bed')
        if body == 'riser-camera-mount':
            # Keep the long dimension along plate X after laying the rail face down.
            mesh.vertices = mesh.vertices[:, [1, 0, 2]] * [-1, 1, 1]
        mesh.apply_translation(-mesh.bounds[0])
        export_held(mesh, target)
        print(body, 'SHA-256', hashlib.sha256(target.read_bytes()).hexdigest())


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out', type=Path)
    export(parser.parse_args().out)
