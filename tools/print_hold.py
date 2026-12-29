"""Status only. Never builds a part or grants approval. Run directly to audit the inventory."""
from pathlib import Path
import hashlib
import json
import re
import sys
from zipfile import ZipFile

PARTS = Path(__file__).resolve().parents[1] / 'parts'
# Only this reviewed Bambu plate can be used for a first fit. Any change needs review.
FIT_PROJECT = 'x-idler-9mm/kevin-x-idler-9mm-18p8-A1-mini.3mf'
FIT_INPUTS = {
    FIT_PROJECT: 'f55b26d2946b4b4cdfb889dbf12448e01a5c1d70b66d89aa517fb67e928cb424',
    FIT_PROJECT.replace('-A1-mini.3mf', '.stl'): 'c58ee016ce4639bd6c27054247d9c39c575d05baa56a5c48943294a72823bd99',
    FIT_PROJECT.replace('-A1-mini.3mf', '.sc'): '068d93c6bf8b844c2156c94b757c9cfc8df5b7627275b2dbddb97c9fdab48de2',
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
    fit_errors = [name for name, digest in FIT_INPUTS.items()
                  if name not in models or hashlib.sha256(models[name].read_bytes()).hexdigest() != digest]
    for name in fit_errors:
        errors.append(f'Idler fit review invalidated by missing or changed {name}')
    for name, path in sorted(models.items()):
        if name == FIT_PROJECT:
            if not any('**FIT PRINT ONLY**' in line and f'`{name}`' in line for line in register.splitlines()):
                errors.append(f'Missing fit print entry for {name}')
            elif not fit_errors:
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
    for path in sorted(PARTS.glob('*/README.md')):
        notice = 'PRINT HOLD — ALL OTHER FILES' if path.parent == (PARTS / FIT_PROJECT).parent else 'PRINT HOLD — ALL PARTS'
        if notice not in path.read_text():
            errors.append(f'Missing hold in {path}')
    print(f'{len(models)} local files checked. Zero production releases. Status check only.')
    return errors


if __name__ == '__main__':
    problems = audit()
    for problem in problems:
        print(problem, file=sys.stderr)
    sys.exit(int(bool(problems)))
