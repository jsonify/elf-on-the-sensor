# Dexcom G7 sensor model (Elf on the Shelf size)

A miniature Dexcom G7 CGM sensor for an Elf on the Shelf toy. No logo or
branding is modelled.

![preview](preview.png)

| File | What it is |
| --- | --- |
| `dexcom_g7_sensor.stl` | 6.35 x 5.41 x 1.11 mm (0.25 in on the long side) |
| `dexcom_g7.py` | Parametric source. Change `TARGET_LENGTH` at the top (27.0 = real size) and run `python dexcom_g7.py` (needs numpy, scipy, trimesh, manifold3d) |

The shape is the real G7 (27 x 23 x 4.7 mm published size) scaled down
uniformly so the long side is 0.25 in. At this size two details change:

- The indicator hole is kept at 0.7 mm across and 0.35 mm deep, a bit larger
  than true scale, so a 0.4 mm nozzle can still form it.
- The two side notches would be under 0.4 mm, so they are left off.

## Printing on a Bambu A1 mini (0.4 mm nozzle)

- Print flat side down, no supports. The flat back is also the side to glue to the toy.
- Use 0.08 mm layer height (about 14 layers). 0.12 mm works but looks steppier.
- Print 4 or more copies at once, spread apart, so each layer has time to cool.
  If you print just one, the A1 mini's slow-down-for-cooling will kick in and
  the top may still droop.
- Textured PEI holds a part this small fine; add a 3 mm brim if it pops loose.
- If the hole fills in, it is cosmetic; a dot of dark paint does the same job.
