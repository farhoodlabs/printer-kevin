"""Status only. Never builds a part or grants approval. Run directly to audit the inventory."""
from pathlib import Path
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from zipfile import ZipFile

PARTS = Path(__file__).resolve().parents[1] / 'parts'
# A changed plate or source needs a fresh review before a fit print.
IDLER = 'x-idler-9mm/kevin-x-idler-9mm-18p8'
ARMS = 'psu-mount/kevin-psu-arms-M5-A1-mini.3mf'
FIT_PROJECTS = {
    'x-camera/kevin-ov5640-housing-A1-mini.3mf': {
        'x-camera/kevin-ov5640-housing-A1-mini.3mf': '069c952ba2359df5dfaf0930ac4948c1c95f0ad8d9e036cb8f5cce9270fd877a',
        'x-camera/kevin-ov5640-cover.sc': '3d6b38303100306dd003c97bc24f4b17761d31a06949d9a7fd34b27dd9e0b610',
        'x-camera/kevin-ov5640-cover.stl': '1b573d70e9b874c59abc11517c007fa38ea1c2da4e4f5ffab01f9958d292ace2',
        'x-camera/kevin-ov5640-back.sc': '3b51fb74b1ff0658aaa651247d08aa4a00f7351c8229b100c3a4e350fdf2ca78',
        'x-camera/kevin-ov5640-back.stl': '24d54b44772eb1dfaf8cf9878524eda561c55d7b3562a97eec128f5a0547243c',
        'x-camera/kevin-x-camera-mount.sc': 'b9b48bb9a0ec1a1167179b84e50dafee6588082c589dad8446587c76a734c1bd',
        'x-camera/kevin-x-camera-mount.stl': '33e348ca1c0b6079d36d3e06053ddc6bd76c0cd892671672f007097e9884470f',
    },
    'x-camera/kevin-x-camera-mount-A1-mini.3mf': {
        'x-camera/kevin-x-camera-mount-A1-mini.3mf': '4be75103881c05b13655e01152464caaa898bd153cae82990e784811926e3e53',
        'x-camera/kevin-x-camera-mount.stl': '33e348ca1c0b6079d36d3e06053ddc6bd76c0cd892671672f007097e9884470f',
        'x-camera/kevin-x-camera-mount.sc': 'b9b48bb9a0ec1a1167179b84e50dafee6588082c589dad8446587c76a734c1bd',
        'x-motor-cage-9mm/kevin-x-motor-cage-9mm-4xM5-clean.stl': '7d77ab08a4defd2b6409abf4e0cc60d9649c14fa4dfb4521489e9872f7f79868',
    },
    'x-motor-cage-9mm/kevin-x-motor-cage-9mm-4xM5-clean-P1S.3mf': {
        'x-motor-cage-9mm/kevin-x-motor-cage-9mm-4xM5-clean-P1S.3mf': '3ef7f356adeeb9fb0d50eaa613f4694a3b0126f5548dbb4c9e2c8328d3e45ca5',
        'x-motor-cage-9mm/kevin-x-motor-cage-9mm-4xM5-clean.stl': '7d77ab08a4defd2b6409abf4e0cc60d9649c14fa4dfb4521489e9872f7f79868',
        'x-motor-cage-9mm/kevin-x-motor-cage-9mm.sc': 'bbf05744e92e1ab713914dda4d651bd4dab4ff0c38a2c1cdeb31d75b9a328904',
    },
    'psu-mount/kevin-psu-rear-cap-square-M3-P1S.3mf': {
        'psu-mount/kevin-psu-rear-cap-square-M3-P1S.3mf': '5e510550c4b73fd894b67c86d8f6072dc0220fa35c7bd37ebdf4316e8666aaa8',
        'psu-mount/kevin-psu-rear-cap.stl': '4d170d2963b436a29cf7a96f9afbc1dd812702618d40907d8ecff1075fcccfbb',
        'psu-mount/kevin-uhp350-rear.sc': '994057d6373cffdd3648343ef7a7a80f2b24a19efa8cdd1e7b34993465873dc7',
        'psu-mount/kevin-psu-iec-panel.stl': '87fdf7eec131d978892f499034f56ba55b442d9876e3645cc8bc8a49cdfd6c3b',
    },
    'screen-mount/kevin-screen-plate-A1-mini.3mf': {
        'screen-mount/kevin-screen-plate-A1-mini.3mf': '7d8f511d42ff599045cccb5cdb6004507bdce1a5e2ce440edca19a0884bb61ca',
        'screen-mount/kevin-screen-plate.stl': '1a4a7c1135cec77070774e987031e8dc716be4519c944480cdce7700284f27ff',
        'front-case/kevin-front-case-bottom.stl': '4fdc82310e6d9709c2bedac348723b093704736afa34e09c9ba2dffb62fefcad',
        'front-case/kevin-front-case-top.stl': '736bb149227ccf3d48eb03777dc4f57c5e45abf8d59d86d5911821402448c766',
    },
    ARMS: {
        ARMS: '8be0292b437d79a0397fde1187571fa73a1fd5ca51960c36ed4f786c625d9b7e',
        'psu-mount/kevin-psu-bracket-front-M5.stl': '0c823ba3b42f130558c26129a1a085c5922b000d8e0302b5094cd64905eb039b',
        'psu-mount/kevin-psu-bracket-rear-M5.stl': 'dd9f1a23f26a1adf4c7d42c65c85c5be650709a53fc0168775f8fe462ed18ace',
        'psu-mount/kevin-uhp350-reinforced.sc': '9d23fa9c9e715aa357416ea89fb7a3253802a1d3a74082c3d7fa9c6c26768b50',
    },
    IDLER + '-A1-mini.3mf': {
        IDLER + '-A1-mini.3mf': 'f55b26d2946b4b4cdfb889dbf12448e01a5c1d70b66d89aa517fb67e928cb424',
        IDLER + '.stl': 'c58ee016ce4639bd6c27054247d9c39c575d05baa56a5c48943294a72823bd99',
        IDLER + '.sc': '068d93c6bf8b844c2156c94b757c9cfc8df5b7627275b2dbddb97c9fdab48de2',
    },
}
# Preserve the original headers on source meshes. Their holds are in the register.
REFERENCES = {'x-motor-cage-9mm/x_motor_cage-9mm-dan-cernogorsky.stl',
              'psu-mount/ratrig-y_idler.stl', 'eva-fbs-9mm/reference/plate.stl',
              'eva-fbs-9mm/reference/left.stl', 'eva-fbs-9mm/reference/right.stl'}
NOTICE = 'PRINT HOLD - DO NOT PRINT. Validate printability and physical assembly first.'
HEADER = NOTICE.encode('ascii').ljust(80, b'\0')


def export_held(mesh, path):
    """Keep the STL face count and triangles verbatim. Only stamp the free header."""
    data = mesh.export(file_type='stl')
    if data[:80] != bytes(80):
        raise ValueError(f'Unexpected STL header on {path}')
    Path(path).write_bytes(HEADER + data[80:])
    print(f'HOLD - DO NOT PRINT: {Path(path).name}')


def print_history(register):
    """Read reported status by STL digest so revised parts start with no reported print."""
    rows = re.findall(r'\|\s*(Printed|Print unconfirmed|Same geometry as printed|In progress|Started, outcome unknown|Abandoned, scrapped|Cancelled|Unprinted|No print reported)\s*\|\s*`([0-9a-f]{64})`\s*\|', register)
    return {digest: status for status, digest in rows}


def support_issues(archive):
    """Screen Bambu settings. Only a toolpath review can establish printability."""
    if not {'Metadata/project_settings.config', 'Metadata/model_settings.config'} <= set(archive.namelist()):
        return ['no Bambu support settings to verify']
    project = json.loads(archive.read('Metadata/project_settings.config'))
    issues = []
    if 'enable_support' not in project:
        issues.append('project support setting unspecified')
    elif str(project['enable_support']).lower() not in ('0', 'false'):
        issues.append('project supports enabled')
    settings = ET.fromstring(archive.read('Metadata/model_settings.config'))
    if any(node.get('value', '').lower() not in ('0', 'false')
           for node in settings.iter() if node.get('key') == 'enable_support'):
        issues.append('support override on plate or object')
    if any(node.get('subtype') == 'support_enforcer' for node in settings.iter()):
        issues.append('support enforcer present')
    if any(re.search(rb'\bpaint_supports\s*=', archive.read(name))
           for name in archive.namelist() if name.endswith('.model')):
        issues.append('support paint present')
    return issues


def audit():
    register = (PARTS / 'README.md').read_text()
    history = print_history(register)
    models = {p.relative_to(PARTS).as_posix(): p for p in PARTS.rglob('*')
              if p.suffix.lower() in {'.stl', '.step', '.stp', '.3mf', '.obj', '.sc'}}
    models.update({p.relative_to(PARTS.parent).as_posix(): p
                   for p in (PARTS.parent / 'cad').rglob('*.sc')})
    errors = []
    reviewed = set()
    for project, inputs in FIT_PROJECTS.items():
        changed = [n for n, digest in inputs.items()
                   if n not in models or hashlib.sha256(models[n].read_bytes()).hexdigest() != digest]
        if changed:
            errors.append(f'Fit review invalidated for {project} by {changed}')
        else:
            reviewed.add(project)
    for name, path in sorted(models.items()):
        detail = ''
        if path.suffix.lower() == '.3mf':
            with ZipFile(path) as archive:
                issues = support_issues(archive)
            if issues:
                detail = '  ' + ', '.join(issues)
                if name in FIT_PROJECTS:
                    errors.append(f'Fit print blocked for {name}{detail}')
                    print(f'HOLD  {name}{detail}')
                    continue
        if name in FIT_PROJECTS:
            if not any('**FIT PRINT ONLY**' in line and f'`{name}`' in line for line in register.splitlines()):
                errors.append(f'Missing fit print entry for {name}')
            elif name in reviewed:
                print(f'FIT PRINT ONLY  {name}')
            continue
        if not any('**HOLD**' in line and f'`{name}`' in line for line in register.splitlines()):
            errors.append(f'Missing hold in parts/README.md for {name}')
        if name not in REFERENCES and path.suffix.lower() == '.stl':
            page = path.with_name('README.md')
            if not page.exists() or not any('**HOLD**' in line and path.name in line
                                            for line in page.read_text().splitlines()):
                errors.append(f'Missing individual hold in {page} for {name}')
            with path.open('rb') as f:
                if f.read(80) != HEADER:
                    errors.append(f'Missing STL warning on {name}')
        if path.suffix.lower() == '.sc':
            with ZipFile(path) as design:
                doc = json.loads(design.read('document.json'))
            for component in [doc, *doc.get('components', [])]:
                if 'PRINT HOLD' not in component.get('metadata', {}).get('description', ''):
                    errors.append(f'Missing CAD warning in {name} on {component.get("name")}')
        if re.fullmatch(r'kevin-((front|rear)-case-(top|bottom)|psu-(bracket-(front|rear)-M5|(front|rear)-cap|iec-panel))\.stl', path.name):
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            detail = '  ' + history.get(digest, 'No print reported for this revision')
        print(f'HOLD  {name}{detail}')
    fit_folders = {(PARTS / name).parent for name in FIT_PROJECTS}
    for path in sorted(PARTS.glob('*/README.md')):
        notice = 'PRINT HOLD — ALL OTHER FILES' if path.parent in fit_folders else 'PRINT HOLD — ALL PARTS'
        if notice not in path.read_text():
            errors.append(f'Missing hold in {path}')
    print(f'{len(models)} local files checked. Zero production releases. Status check only.')
    return errors


if __name__ == '__main__':
    problems = audit()
    for problem in problems:
        print(problem, file=sys.stderr)
    sys.exit(int(bool(problems)))
