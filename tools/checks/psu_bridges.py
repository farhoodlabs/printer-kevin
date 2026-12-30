"""Check the keyed rear shell and square-nut roofs in Bambu Studio G-code.

One upright, unrotated shell, 0.20 mm layers, relative extrusion. The contour
moves are important. Bambu can turn an inner wall in air before its first
Bridge move even when the separate bridge infill runs straight across.
"""
import argparse
import math
import re
from collections import defaultdict
from pathlib import Path

from shapely import LineString, Point, box, union_all


def segment(code, a, b, fields):
    if code == 'G1':
        return LineString([a, b])
    # Include the small curved connectors between parallel bridge lines.
    x, y = a[0] + fields['I'], a[1] + fields['J']
    radius = math.dist(a, (x, y))
    start = math.atan2(a[1]-y, a[0]-x)
    end = math.atan2(b[1]-y, b[0]-x)
    sign = 1 if code == 'G3' else -1
    turn = sign * ((sign * (end - start)) % math.tau)
    n = max(2, math.ceil(abs(turn)*32))
    angles = [start + turn*i/n for i in range(1, n)]
    return LineString([a, *((x + radius*math.cos(t), y + radius*math.sin(t)) for t in angles), b])


def paths(path):
    layers = defaultdict(list)
    layer, width, feature, xy = 0, 0., '', (0., 0.)
    relative = False
    with path.open() as stream:
        for line in stream:
            if line.startswith('; Z_HEIGHT: '):
                z = float(line.split()[-1])
                layer = round(z*5)
                if not math.isclose(z, .2*layer, abs_tol=.001):
                    raise ValueError('Use 0.20 mm layers')
                if layer > 34:
                    break
            elif line.startswith('; LINE_WIDTH: '):
                width = float(line.split()[-1])
            elif line.startswith('; FEATURE: '):
                feature = line[11:].strip()
            elif line.startswith(('M82', 'M83')):
                relative = line.startswith('M83')
            elif layer and line.startswith(('G0 ', 'G1 ', 'G2 ', 'G3 ')):
                fields = {k: float(v) for k, v in re.findall(r'([XYEIJ])([-.0-9]+)', line.split(';')[0])}
                a = xy
                xy = fields.get('X', xy[0]), fields.get('Y', xy[1])
                if fields.get('E', 0) <= 0 or xy == a or feature == 'Custom':
                    continue
                if not relative or width <= 0 or line.startswith('G0 '):
                    raise ValueError('Expected relative extrusion and positive line width')
                if layer in (13, 14, 25, 26, 27, 33, 34):
                    layers[layer].append((segment(line[:2], a, xy, fields), width))
    return layers


def check(path):
    layers = paths(path)
    plastic = {l: union_all([s.buffer(w/2, quad_segs=6) for s, w in moves])
               for l, moves in layers.items()}
    left, bottom, right, top = plastic[25].bounds
    if abs(right-left-57.2) > .02 or abs(top-bottom-68.2) > .02:
        raise ValueError('Unexpected shell placement or size')

    def roof(layer, name, xmin, ymin, xmax, ymax, axis):
        # Test the central part of each roof. The 0.3 mm edge strip includes
        # the round turn from a wall to a straight span. Check both bead ends
        # against material already printed on the previous layer.
        area = box(left+xmin, bottom+ymin, left+xmax, bottom+ymax).buffer(-.30)
        prev = plastic[layer-1]
        if prev.intersection(area).area > .01 or area.difference(plastic[layer]).area > .02:
            raise ValueError(f'{name} L{layer}: missing gap or incomplete roof')
        passed = 0
        for line, width in layers[layer]:
            if not line.intersects(area):
                continue
            a, b = line.coords[0], line.coords[-1]
            if len(line.coords) != 2 or abs(a[1-axis] - b[1-axis]) > .05:
                raise ValueError(f'{name} L{layer}: turns over opening {line.bounds}')
            if max(prev.distance(Point(end)) for end in (a, b)) > width/2 + .002:
                raise ValueError(f'{name} L{layer}: unanchored pass {line.bounds}')
            passed += 1
        if not passed:
            raise ValueError(f'{name} L{layer}: no passes')
        print(f'{name} L{layer}: {passed} straight passes across {(xmax-xmin, ymax-ymin)[axis]:g} mm '
              f'in {"XY"[axis]}, both ends overlap prior layer')

    roof(14, 'upper lip', 11.45, 3.35, 45.75, 5.65, 1)
    roof(14, 'lower lip', 17.45, 62.55, 39.75, 64.85, 1)
    for name, x in [('outer', 8.1), ('inner', 49.1)]:
        roof(26, name+' entry', x-3, 25.3, x+3, 32.3, 0)
        roof(26, name+' stop', x-3, 35.9, x+3, 36.95, 0)
        for dx in (-3., 1.8):
            roof(27, name+' shoulder', x+dx, 32.3, x+dx+1.2, 35.9, 1)
        roof(34, name+' tip', x-1.8, 32.3, x+1.8, 35.9, 0)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('gcode', type=Path)
    check(parser.parse_args().gcode)
