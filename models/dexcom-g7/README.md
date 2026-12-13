# Dexcom G7 sensor model

A printable stand-in for a Dexcom G7 CGM sensor, for test-fitting accessories.
No logo or branding is modelled.

![preview](preview.png)

| File | What it is |
| --- | --- |
| `dexcom_g7_sensor.stl` | The puck alone, 27 x 23 x 4.7 mm |
| `dexcom_g7_with_patch.stl` | Puck on a 43 mm round, 0.6 mm adhesive patch |
| `dexcom_g7_patch_only.stl` + `dexcom_g7_sensor_raised.stl` | Skirt and puck as separate parts that line up, for a white skirt and beige puck with the AMS lite |
| `dexcom_g7.py` | Parametric source. Edit the constants at the top and run `python dexcom_g7.py` (needs numpy, scipy, trimesh, manifold3d) |

Size comes from the published 27 x 23 x 4.7 mm wearable dimensions. The outline
curve, edge rounding, side notches, indicator hole and patch diameter are
estimated from photos, so measure a real sensor and adjust if a tight fit matters.

## Printing on a Bambu A1 mini

- Print flat side down, no supports needed.
- 0.12 mm or 0.08 mm layer height gives the smoothest rounded top.
- White or beige PLA looks closest to the real thing.
- The patch version prints as one piece; its 0.6 mm skirt is 3 layers at 0.2 mm.
- Two colours: in Bambu Studio, import both `patch_only` and `sensor_raised`,
  answer "Yes" when asked to load them as one object with multiple parts,
  then assign a filament to each part.
