"""Frame dimensions and test gauges for the SolidCraft UHP parts."""
from manifold3d import Manifold

# Relative to the extrusion side and idler bottom. The STEP idler face is
# 0.024 mm forward of the nominal drawing. Keep the bracket ends at Y=91.
FACE = 128.024093
# Local CAD dimensions. build.py applies the common placement to all installed parts.
RIGHT = -67.2
LEFT = RIGHT - 57.2
H = 66.5
X_BOLT = -72.8
END_Z = (20., 46.)
DEPTH = 0.8


def box(x, y, z, X, Y, Z):
    return Manifold.cube([X-x, Y-y, Z-z]).translate([x, y, z])


def cyl_x(y, z, x0, x1, r):
    return Manifold.cylinder(x1-x0, r, r, 64).rotate([0, 90, 0]).translate([x0, y, z])


def cyl_y(x, z, y0, y1, r):
    return Manifold.cylinder(y1-y0, r, r, 64).rotate([-90, 0, 0]).translate([x, y0, z])
