"""Inspect existing meshes at 0.20 mm layer centres, without rebuilding or slicing G-code.

An isolated start is a connected cross-section with no positive-area overlap
with the previous layer. This ideal geometry test cannot judge extrusion,
bridges between supports, tolerances, adhesion or assembly.
"""
from pathlib import Path
import sys

import numpy as np
import trimesh
from manifold3d import Manifold, Mesh

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from print_hold import NOTICE, PARTS, REFERENCES


def check(path):
    t = trimesh.load(path)
    if not t.is_volume or t.body_count != 1:
        raise ValueError('expected one closed volume')
    if abs(t.bounds[0, 2]) > .001:
        raise ValueError('mesh is off the build plate')
    body = Manifold(Mesh(vert_properties=t.vertices.astype('f'), tri_verts=t.faces.astype('I')))
    if body.is_empty():
        raise ValueError('could not read solid')
    previous = None
    starts = []
    for index, z in enumerate(np.arange(.1, t.bounds[1, 2], .2), 1):
        layer = body.slice(z)
        for region in layer.decompose():
            if previous is not None and (region ^ previous).is_empty():
                starts.append((index, z, region))
        previous = layer
    print(f'HOLD {path.name}: {len(starts)} isolated starts')
    for index, z, region in starts[:5]:
        bounds = ', '.join(f'{v:.2f}' for v in region.bounds())
        print(f'   layer {index} at Z {z:.2f}, XY bounds [{bounds}], area {region.area():.3f} mm2')


if __name__ == '__main__':
    print(NOTICE)
    print('Ideal sections only, 0.20 mm layers. Zero starts gives no release.')
    if len(sys.argv) > 1:
        paths = map(Path, sys.argv[1:])
    else:
        paths = (p for p in sorted(PARTS.rglob('*.stl'))
                 if p.relative_to(PARTS).as_posix() not in REFERENCES)
    for path in paths:
        check(path)
