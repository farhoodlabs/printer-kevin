"""Rear panel, shared gauges and optional local mark in printer coordinates (mm).
The front shell and both boss features live in kevin-uhp350-cap.sc.
The optional engraving uses the owner's local monochrome SVG.
"""
import re
from xml.etree import ElementTree

import numpy as np
from manifold3d import CrossSection, Manifold
from shapely.geometry import Polygon
from shapely.geometry.polygon import orient

# Relative to the extrusion side and idler bottom. The STEP idler face is
# 0.024 mm forward of the nominal drawing. Keep the bracket ends at Y=91.
FACE = 128.024093
GAP = 15.0
RIGHT = -52.2 - GAP
LEFT = RIGHT - 57.2
H = 66.5
X_BOLT = -74.5
END_Z = (18.1, 48.1)
DEPTH = 0.8


def box(x, y, z, X, Y, Z):
    return Manifold.cube([X-x, Y-y, Z-z]).translate([x, y, z])


def cyl_x(y, z, x0, x1, r):
    return Manifold.cylinder(x1-x0, r, r, 64).rotate([0, 90, 0]).translate([x0, y, z])


def cyl_y(x, z, y0, y1, r):
    return Manifold.cylinder(y1-y0, r, r, 64).rotate([-90, 0, 0]).translate([x, y0, z])


def section(poly):
    p = orient(poly, 1)
    return CrossSection([np.asarray(ring.coords)[:-1] for ring in [p.exterior, *p.interiors]])


def prism_x(poly, x, X):
    return Manifold.extrude(section(poly), X-x).transform(
        np.array([[0, 0, 1, x], [1, 0, 0, 0], [0, 1, 0, 0]], float))


def trim(body, normal, point, inset=0):
    n = np.asarray(normal, float)
    n /= np.linalg.norm(n)
    return body.trim_by_plane(-n, inset - n @ point)


def engraving(path):
    """Read the straight, closed M/L/Z paths in the Farhood Labs F-side mark.

    Follow the SVG's even-odd fill rule so that the prompt inside the block
    remains at the original surface. Looking at +Y, screen right is -X.
    """
    root = ElementTree.parse(path).getroot()
    paths = root.findall('{http://www.w3.org/2000/svg}path')
    if len(root) != 1 or len(paths) != 1 or paths[0].get('fill-rule') != 'evenodd':
        raise ValueError('Expected the monochrome F-side SVG with one even-odd path')
    if 'transform' in root.attrib or 'transform' in paths[0].attrib:
        raise ValueError('Export the mark without transforms')
    data = paths[0].get('d', '').strip()
    number = r'-?\d+(?:\.\d+)?'
    point = rf'{number}[,\s]+{number}'
    if not re.fullmatch(rf'(?:M{point}(?:L{point}){{2,}}Z\s*)+', data):
        raise ValueError('Expected absolute, closed polygon outlines using M, L and Z')
    rings = []
    for contour in data.split('Z')[:-1]:
        coords = np.array(re.findall(number, contour), float).reshape(-1, 2)
        if not Polygon(coords).is_valid:
            raise ValueError('Invalid mark outline')
        rings.append(coords)
    vertices = np.vstack(rings)
    center = (vertices.min(axis=0) + vertices.max(axis=0))/2
    scale = 30.4 / np.ptp(vertices, axis=0).max()
    profile = CrossSection.even_odd([[-98.618, 35.9] - (ring-center)*scale for ring in rings])
    if profile.is_empty():
        raise ValueError('Empty mark')
    return Manifold.extrude(profile, DEPTH+.1).transform(
        np.array([[1, 0, 0, 0], [0, 0, -1, FACE+.1], [0, 1, 0, 0]]))


def rear_panel():
    """Independent plain plate for the four existing rear cover screw centres."""
    x = -113.85
    panel = box(x, -190.6, -1, x+2.7, -129, 67.2)
    panel = trim(panel, [-3, 2, 0], [x, -132, 0])
    for sign, z in [(-1, -1), (1, 67.2)]:
        panel = trim(panel, [-1, 0, sign], [x+2, 0, z])
        panel = trim(panel, [0, 1, sign], [x, -132, z])
    for y in [-183.6, -136]:
        for z in [3, 63.2]:
            panel -= cyl_x(y, z, x-1, x+3, 1.6) + cyl_x(y, z, x-1, x+1.5, 3)
    return panel
