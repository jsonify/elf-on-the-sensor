"""Parametric, printable stand-in for an Omnipod 5 insulin Pod.

Published Pod size: 1.53 x 2.05 x 0.57 in = 39 x 52 x 14.5 mm, 26 g
(ADCES danatech product page). The plan-view taper, sloped top, edge rounding,
cannula window and adhesive pad outline are approximated from photos.
No logo or branding is modelled.

Usage:  python omnipod_5.py [outdir]
Writes omnipod_5_pod.stl (Pod only), omnipod_5_with_patch.stl (one piece),
and omnipod_5_patch_only.stl + omnipod_5_pod_raised.stl, a matched pair for
two-colour printing (load both as parts of one object; they line up).
Requires: numpy, trimesh, manifold3d
"""
import sys
import numpy as np
import trimesh
import manifold3d as m3d

# ---- parameters (mm) -------------------------------------------------------
LENGTH = 52.0            # long axis (X)
WIDTH = 39.0             # short axis (Y), at the wide end
HEIGHT = 14.5            # tallest point of the Pod (wide end)
LOW_END_HEIGHT = 11.5    # height at the narrow end (top slopes down toward it)
SQUARENESS = 3.0         # superellipse exponent: 2 = ellipse, higher = boxier
TAPER = 0.12             # narrow end is this fraction narrower than the wide end
WALL_FRAC = 0.40         # straight vertical side, as a fraction of local height
FILLET_INSET = 6.0       # how far the big rounded top edge pulls in
DOME_RISE = 0.8          # extra rise of the top face toward the centre
WINDOW = (9.0, 5.0)      # cannula viewing window: length x width (stadium)
WINDOW_POS = (10.0, 0.0) # toward the narrow end
WINDOW_DEPTH = 0.6
PATCH_MARGIN = 6.0       # adhesive pad border beyond the Pod outline
PATCH_T = 0.6
N = 240                  # outline resolution


def outline(n=N):
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    a, b, p = LENGTH / 2, WIDTH / 2, SQUARENESS
    x = a * np.sign(np.cos(t)) * np.abs(np.cos(t)) ** (2 / p)
    y = b * np.sign(np.sin(t)) * np.abs(np.sin(t)) ** (2 / p)
    # narrow the +X end; wide end (-X) keeps the full width
    y = y * (1 - TAPER * (x / a + 1) / 2)
    y = y * WIDTH / (y.max() - y.min())
    return np.column_stack([x, y])


def local_height(x):
    """Top-surface height before doming: HEIGHT at -X sloping to LOW_END_HEIGHT at +X."""
    f = np.clip((x + LENGTH / 2) / LENGTH, 0, 1)
    return HEIGHT - DOME_RISE + (LOW_END_HEIGHT - HEIGHT) * f


def normals(pts):
    d = np.roll(pts, -1, 0) - np.roll(pts, 1, 0)
    nrm = np.column_stack([d[:, 1], -d[:, 0]])
    return nrm / np.linalg.norm(nrm, axis=1)[:, None]


def pod_mesh():
    pts = outline()
    nrm = normals(pts)  # outward for CCW outline
    rings = [(pts, np.zeros(len(pts)))]
    rings.append((pts, WALL_FRAC * local_height(pts[:, 0])))
    for ang in np.linspace(0, np.pi / 2, 14)[1:]:
        r = pts - nrm * FILLET_INSET * (1 - np.cos(ang))
        h = local_height(r[:, 0])
        rings.append((r, h * (WALL_FRAC + (1 - WALL_FRAC) * np.sin(ang))))
    edge = rings[-1][0]
    for s in np.linspace(1, 0, 10)[1:-1]:
        r = edge * s
        rings.append((r, local_height(r[:, 0]) + DOME_RISE * (1 - s ** 2)))
    verts = np.vstack([np.column_stack([r, z]) for r, z in rings])
    n, faces = len(pts), []
    for k in range(len(rings) - 1):
        for i in range(n):
            a, b = k * n + i, k * n + (i + 1) % n
            faces += [[a, b, b + n], [a, b + n, a + n]]
    top, bot = len(verts), len(verts) + 1
    verts = np.vstack([verts, [0, 0, local_height(0.0) + DOME_RISE], [0, 0, 0]])
    last = (len(rings) - 1) * n
    for i in range(n):
        faces.append([last + i, last + (i + 1) % n, top])
        faces.append([(i + 1) % n, i, bot])
    # the rounded edges pull the peak inward; scale so the peak is exactly HEIGHT
    verts[:, 2] *= HEIGHT / verts[:, 2].max()
    mesh = trimesh.Trimesh(verts, np.array(faces), process=True)
    mesh.fix_normals()
    return mesh


def to_manifold(mesh):
    return m3d.Manifold(m3d.Mesh(vert_properties=np.asarray(mesh.vertices, np.float32),
                                 tri_verts=np.asarray(mesh.faces, np.uint32)))


def to_trimesh(man):
    m = man.to_mesh()
    return trimesh.Trimesh(m.vert_properties[:, :3], m.tri_verts)


def patch_manifold():
    cs = m3d.CrossSection([outline().tolist()]).offset(
        PATCH_MARGIN, m3d.JoinType.Round, quality=96)
    return cs.extrude(PATCH_T)


def pod_manifold():
    pod = to_manifold(pod_mesh())
    wl, ww = WINDOW
    r = ww / 2
    stadium = m3d.CrossSection.circle(r, 48).translate([-(wl / 2 - r), 0]) + \
        m3d.CrossSection.circle(r, 48).translate([wl / 2 - r, 0]) + \
        m3d.CrossSection.square([wl - ww, ww], center=True)
    wx, wy = WINDOW_POS
    # top surface height at the window's high edge, so the recess is never shallower
    pts = pod_mesh().vertices
    inside = (np.abs(pts[:, 0] - wx) < wl / 2) & (np.abs(pts[:, 1] - wy) < ww / 2)
    z0 = pts[inside, 2].min() - WINDOW_DEPTH  # full outline cut even where the top slopes
    cut = stadium.extrude(10).translate([wx, wy, z0])
    return pod - cut


def build(with_patch):
    pod = pod_manifold()
    if with_patch:
        pod = pod.translate([0, 0, PATCH_T]) + patch_manifold()
    return to_trimesh(pod)


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    for name, wp in (("omnipod_5_pod", False), ("omnipod_5_with_patch", True)):
        m = build(wp)
        m.export(f"{out}/{name}.stl")
        print(name, "watertight:", m.is_watertight, "extents:", np.round(m.extents, 2))
    to_trimesh(patch_manifold()).export(f"{out}/omnipod_5_patch_only.stl")
    raised = build(False)
    raised.apply_translation([0, 0, PATCH_T])
    raised.export(f"{out}/omnipod_5_pod_raised.stl")
