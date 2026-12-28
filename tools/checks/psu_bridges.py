"""Read Bambu Studio's rear shell G-code for the two IEC lip channels (0.20 mm).
Only covers centred, unrotated rear shells with relative extrusion. No printer control.
"""
import argparse
import re
from pathlib import Path

from shapely import LineString, Point, union_all


def check(path):
    z = width = 0.
    feature = ''
    xy = (0., 0.)
    walls, spans = [], []
    for line in path.read_text().splitlines():
        if line.startswith('; Z_HEIGHT: '):
            z = float(line.split()[-1])
            if z > 2.8:
                break
        elif line.startswith('; LINE_WIDTH: '):
            width = float(line.split()[-1])
        elif line.startswith('; FEATURE: '):
            feature = line[11:].strip()
        elif z in (2.6, 2.8) and line.startswith(('G1 ', 'G2 ', 'G3 ')):
            fields = {k: float(v) for k, v in re.findall(r'([XYE])([-.0-9]+)', line.split(';')[0])}
            start = xy
            xy = fields.get('X', xy[0]), fields.get('Y', xy[1])
            if fields.get('E', 0) <= 0 or xy == start:
                continue
            if z == 2.6 and line.startswith('G1 ') and feature in ('Outer wall', 'Inner wall'):
                walls.append(LineString([start, xy]).buffer(width / 2))
            if z == 2.8 and feature == 'Bridge':
                if not line.startswith('G1 '):
                    raise ValueError('Inspect curved bridge toolpath')
                if abs(start[1] - xy[1]) >= 2.3:
                    spans.append((start, xy))
                elif abs(start[0] - xy[0]) > 1:
                    raise ValueError('Bridge travels along the channel')
    support = union_all(walls)
    if not spans:
        raise ValueError("No bridge spans at Z2.8")
    rows = [(a[1] + b[1]) / 2 for a, b in spans]
    middle = (min(rows) + max(rows)) / 2
    for label, length in [('upper', 34.3), ('lower', 22.3)]:
        group = [(a, b) for a, b in spans if ((a[1] + b[1]) / 2 < middle) == (label == 'upper')]
        if not group:
            raise ValueError('Missing roof')
        xs = sorted((a[0] + b[0]) / 2 for a, b in group)
        if xs[-1] - xs[0] < length or max(b - a for a, b in zip(xs, xs[1:])) > .45:
            raise ValueError('Incomplete bridge row')
        if any(abs(a[0] - b[0]) > .05 for a, b in group):
            raise ValueError('Bridge is not across the short gap')
        unsupported = sum(not support.covers(Point(p)) for span in group for p in span)
        print(f'{label} channel {length:.1f} x 2.3 mm, {len(group)} passes, '
              f'{unsupported} of {2*len(group)} endpoints outside prior wall paths')
        if unsupported:
            raise ValueError('Inspect unanchored bridge ends')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('gcode', type=Path)
    check(parser.parse_args().gcode)
