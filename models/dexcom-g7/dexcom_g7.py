"""Parametric, printable stand-in for a Dexcom G7 CGM sensor.

Published wearable size: 27 x 23 x 4.7 mm (ADCES danatech product page).
The outline, edge fillet and indicator hole are approximated from photos.
No logo or branding is modelled.

The shape is modelled at real size, then scaled uniformly so its long side is
TARGET_LENGTH (a miniature for an Elf on the Shelf toy by default). Small
details are clamped to stay printable with a 0.4 mm nozzle.

Usage:  python dexcom_g7.py [outdir]
Writes dexcom_g7_sensor.stl.
Requires: numpy, trimesh, manifold3d
"""
import sys
import numpy as np
import trimesh
import manifold3d as m3d

# ---- output size ------------------------------------------------------------
TARGET_LENGTH = 6.35     # final long side in mm (0.25 in). Use 27.0 for real size.
MIN_HOLE_D = 0.7         # smallest indicator hole kept, final mm
MIN_HOLE_DEPTH = 0.35
MIN_NOTCH_D = 0.6        # notches smaller than this are left off

# ---- real-size shape parameters (mm) ----------------------------------------
LENGTH = 27.0            # long axis (X)
WIDTH = 23.0             # short axis (Y)
HEIGHT = 4.7             # total puck height, top of dome
SQUARENESS = 2.6         # superellipse exponent: 2 = ellipse, higher = boxier
TOP_BULGE = 0.6          # extra half-width on the +Y side (slight asymmetry)
WALL_HEIGHT = 2.0        # straight vertical side before the fillet starts
FILLET_INSET = 2.4       # how far the rounded edge pulls in from the outline
DOME_RISE = 0.45         # extra rise of the top face toward the centre
HOLE_D = 1.6             # indicator hole diameter
HOLE_DEPTH = 1.2
HOLE_POS = (-5.2, 0.3)   # left of centre, as on the real sensor
NOTCH_D = 1.6            # small side notches at the ends of the long axis
NOTCH_DEPTH = 0.6
N = 240                  # outline resolution


def outline(n=N):
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    a, b, p = LENGTH / 2, WIDTH / 2, SQUARENESS
    x = a * np.sign(np.cos(t)) * np.abs(np.cos(t)) ** (2 / p)
    y = b * np.sign(np.sin(t)) * np.abs(np.sin(t)) ** (2 / p)
    # widen the top side a touch and shift so the overall size stays WIDTH
    y = np.where(y > 0, y * (1 + TOP_BULGE / b), y)
    y = y * WIDTH / (y.max() - y.min())
    y -= (y.max() + y.min()) / 2
    return np.column_stack([x, y])


def normals(pts):
    d = np.roll(pts, -1, 0) - np.roll(pts, 1, 0)
    nrm = np.column_stack([d[:, 1], -d[:, 0]])
    return nrm / np.linalg.norm(nrm, axis=1)[:, None]


def puck_mesh():
    pts = outline()
    nrm = normals(pts)  # outward for CCW outline
    rings = [(pts, 0.0), (pts, WALL_HEIGHT)]
    fillet_h = HEIGHT - DOME_RISE - WALL_HEIGHT
    for ang in np.linspace(0, np.pi / 2, 12)[1:]:
        inset = FILLET_INSET * (1 - np.cos(ang))
        z = WALL_HEIGHT + fillet_h * np.sin(ang)
        rings.append((pts - nrm * inset, z))
    edge = rings[-1][0]
    for s in np.linspace(1, 0, 10)[1:-1]:
        rings.append((edge * s, HEIGHT - DOME_RISE * s ** 2))
    verts, faces = [], []
    for r, z in rings:
        verts.append(np.column_stack([r, np.full(len(r), z)]))
    verts = np.vstack(verts)
    n = len(pts)
    for k in range(len(rings) - 1):
        for i in range(n):
            a, b = k * n + i, k * n + (i + 1) % n
            c, d = a + n, b + n
            faces += [[a, b, d], [a, d, c]]
    top = len(verts)
    bot = top + 1
    verts = np.vstack([verts, [0, 0, HEIGHT], [0, 0, 0]])
    last = (len(rings) - 1) * n
    for i in range(n):
        faces.append([last + i, last + (i + 1) % n, top])
        faces.append([(i + 1) % n, i, bot])
    mesh = trimesh.Trimesh(verts, np.array(faces), process=True)
    mesh.fix_normals()
    return mesh


def to_manifold(mesh):
    return m3d.Manifold(m3d.Mesh(vert_properties=np.asarray(mesh.vertices, np.float32),
                                 tri_verts=np.asarray(mesh.faces, np.uint32)))


def to_trimesh(man):
    m = man.to_mesh()
    return trimesh.Trimesh(m.vert_properties[:, :3], m.tri_verts)


def build():
    scale = TARGET_LENGTH / LENGTH
    puck = to_manifold(puck_mesh())
    hole_d = max(HOLE_D * scale, MIN_HOLE_D) / scale
    hole_depth = max(HOLE_DEPTH * scale, MIN_HOLE_DEPTH) / scale
    hole = m3d.Manifold.cylinder(hole_depth + 1, hole_d / 2, hole_d / 2, 48) \
        .translate([HOLE_POS[0], HOLE_POS[1], HEIGHT - hole_depth])
    puck = puck - hole
    if NOTCH_D * scale >= MIN_NOTCH_D:
        for sx in (-1, 1):
            notch = m3d.Manifold.cylinder(HEIGHT + 2, NOTCH_D / 2, NOTCH_D / 2, 32) \
                .translate([sx * (LENGTH / 2 + NOTCH_D / 2 - NOTCH_DEPTH), 0, -1])
            puck = puck - notch
    mesh = to_trimesh(puck)
    mesh.apply_scale(scale)
    return mesh


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    m = build()
    m.export(f"{out}/dexcom_g7_sensor.stl")
    print("watertight:", m.is_watertight, "extents mm:", np.round(m.extents, 2))
