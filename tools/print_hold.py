"""Status only. Never builds a part or grants approval. Run directly to audit the inventory."""
from pathlib import Path
import hashlib
import json
import re
import sys
from zipfile import ZipFile

PARTS = Path(__file__).resolve().parents[1] / 'parts'
# A changed plate or source needs a fresh review before a fit print.
IDLER = 'x-idler-9mm/kevin-x-idler-9mm-18p8'
CAMERA = 'riser-camera-mount/kevin-ov5640'
ARMS = 'psu-mount/kevin-psu-arms-M5-A1-mini.3mf'
FIT_PROJECTS = {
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
    CAMERA + '-square-nut-A1-mini.3mf': {
        CAMERA + '-back.sc': 'eb8816d0cf1e1dba6fe9420386865c3f1c65be501b83cb45b9a017d5ce6bc210',
        CAMERA + '-back.stl': 'e05b8b359aff8dfa1a4051a4976c6d5390437e04209bc2c98fc4f0e45905e109',
        CAMERA + '-cover.sc': 'b6c8fbb1bd065be9f01dcddc0c4ba2ee19bb97b0fd65271cc5719cc1f59add67',
        CAMERA + '-cover.stl': '32f6bcb565d5c9134dbe232f8d79e570cf1d15e77fd05e77f8997dc6acb2c162',
        CAMERA + '-square-nut-A1-mini.3mf': '35f74618c88723f2e86eb081c10134312ee457027adde2a99db3dfe9c2788094',
        'riser-camera-mount/kevin-riser-camera-mount.sc': 'fccb8bf1438eec52fb85531151a5973fac91434362fca585391baf6b0b2392e8',
        'riser-camera-mount/kevin-riser-camera-mount.stl': '305e3a7fcd5801eaf05f49e0bf3bf7a8682faa5f2b063bb430329cbf2c903abc',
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
        detail = ''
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
