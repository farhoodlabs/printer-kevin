"""Build the reinforced UHP-350 mount in printer coordinates and print orientation.

Usage: python build.py OUT ratrig-y_idler.stl [--logo-svg LOCAL_F_MARK.svg] (requires solidcraft-cli)
X=-30 at the extrusion's PSU side, +Y forward, Z=0 at the idler bottom.
The default build is public. Only the local build cuts the marks on the nose and rear side.
"""
import argparse
import pickle
from pathlib import Path
import numpy as np
import trimesh
from manifold3d import Manifold, Mesh
from brackets import CAD_TO_FRAME_X, brackets, cap_mesh, FRONT, REAR, SLOT_Z, XP, YFRONT, YREAR, ZP, M3_Z
from endcap import (box, engraving,
                    FACE, LEFT, X_BOLT, END_Z, DEPTH)
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from print_hold import export_held


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('out', type=Path)
parser.add_argument('idler', type=Path)
parser.add_argument('--logo-svg', type=Path, help='Local Farhood Labs F-side monochrome SVG')
parser.add_argument('--solidcraft', action='store_true', help='Also write meshes placed in the Kevin STEP assembly')
args = parser.parse_args()
out = args.out
out.mkdir(parents=True, exist_ok=True)

it = trimesh.load(args.idler)
v = it.vertices
idler = trimesh.Trimesh(np.c_[-v[:, 0]-23.6, FACE-v[:, 2], 35.75-v[:, 1]], it.faces)
if not np.allclose(idler.bounds, [[-52.2, FACE-48, 0], [5, FACE, 66.5]], atol=.01):
    raise ValueError("Expected Rat Rig PP000044 y_idler in print orientation")
psu = box(XP-31, YREAR, ZP[0], XP, YFRONT, ZP[1])
cap, back = cap_mesh(), cap_mesh(rear=True)
if args.logo_svg:
    plain = Manifold(Mesh(cap.vertices.astype('f'), cap.faces.astype('I')))
    cap = plain - engraving(args.logo_svg)
    back = Manifold(Mesh(back.vertices.astype('f'), back.faces.astype('I'))) - engraving(args.logo_svg, rear=True)


def mesh(m):
    g = m.to_mesh()
    return trimesh.Trimesh(g.vert_properties[:, :3], g.tri_verts)


def export(name, body, rotation):
    t = body if isinstance(body, trimesh.Trimesh) else mesh(body)
    if not t.is_volume or t.body_count != 1 or not np.isclose(np.linalg.det(rotation), 1):
        raise ValueError(f'{name}: expected one closed, correctly oriented solid')
    mounted = t.copy().apply_translation([CAD_TO_FRAME_X, 0, 0])
    export_held(mounted, out / f'assembled-{name}.stl')
    if args.solidcraft and name != 'nut-sample':
        # Keep the CAD placement separate from both the ideal extrusion frame
        # and the slicer orientation. The idler bottom defines assembly Z.
        placed = mounted.copy().apply_translation([-.032136873, 0, -.048833795])
        export_held(placed, out / f'placed-{name}.stl')
    q = trimesh.Trimesh(t.vertices @ np.transpose(rotation), t.faces)
    q.apply_translation(-q.bounds[0])
    if not q.is_volume or not np.isclose(t.volume, q.volume):
        raise ValueError(f'{name}: invalid print transform')
    export_held(q, out / f'kevin-psu-{name}.stl')
    print(f'{name:20s} {q.volume/1000:6.2f} cm³   print size {q.extents.round(3)} mm')


# Both caps stand on their end faces with the nut keepers pointing up.
front_down = [[1, 0, 0], [0, 0, 1], [0, -1, 0]]
rear_down = [[1, 0, 0], [0, 0, -1], [0, 1, 0]]
front, rear, sample = brackets()
export('bracket-front', front, rear_down)
export('bracket-rear', rear, front_down)
export('nut-sample', sample, rear_down)
export('front-cap', cap, front_down)
export('rear-cap', back, rear_down)
export('iec-panel', cap_mesh(panel=True), rear_down)

export_held(idler, out / 'ref-idler.stl')
export_held(mesh(psu), out / 'ref-psu.stl')
with (out / 'ref.pkl').open('wb') as f:
    pickle.dump(dict(XP=XP, ZP=ZP, YS0=YREAR, YFRONT=YFRONT, M3_Z=M3_Z, SLOT_Z=SLOT_Z,
                     FRONT=FRONT, REAR=REAR, X_BOLT=X_BOLT+CAD_TO_FRAME_X, END_Z=END_Z, LEFT=LEFT+CAD_TO_FRAME_X,
                     FACE=FACE, PT=31., M3_END=3., ENGRAVING=DEPTH if args.logo_svg else 0), f)
