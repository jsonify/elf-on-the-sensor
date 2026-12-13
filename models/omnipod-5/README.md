# Omnipod 5 Pod model

A printable stand-in for an Omnipod 5 insulin Pod, for test-fitting accessories.
No logo or branding is modelled.

![preview](preview.png)

| File | What it is |
| --- | --- |
| `omnipod_5_pod.stl` | The Pod alone, 52 x 39 x 14.5 mm |
| `omnipod_5_with_patch.stl` | Pod on a 0.6 mm adhesive pad with a 6 mm border (64 x 51 mm overall) |
| `omnipod_5_patch_only.stl` + `omnipod_5_pod_raised.stl` | Pad and Pod as separate parts that line up, for a white pad and a different-colour Pod with the AMS lite |
| `omnipod_5.py` | Parametric source. Edit the constants at the top and run `python omnipod_5.py` (needs numpy, trimesh, manifold3d) |

Size comes from the published 1.53 x 2.05 x 0.57 in (39 x 52 x 14.5 mm) Pod
dimensions. The plan-view taper, how far the top slopes down toward the narrow
end, the edge rounding, the cannula window recess and the adhesive pad border
are estimated from photos, so measure a real Pod and adjust if a tight fit matters.

## Printing on a Bambu A1 mini

- Print flat side down, no supports needed. Everything fits easily on the 180 mm bed.
- 0.12 mm layer height gives a smooth rounded top; 0.2 mm is fine for a quick test.
- 15% infill is plenty; the Pod prints in under an hour at 0.2 mm.
- The patch version prints as one piece; its 0.6 mm pad is 3 layers at 0.2 mm.
  A brim isn't needed, but slow the first layer if the thin pad edge lifts.
- Two colours: in Bambu Studio, import both `patch_only` and `pod_raised`,
  answer "Yes" when asked to load them as one object with multiple parts,
  then assign a filament to each part.
