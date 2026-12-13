# Omnipod 5 Pod miniature

A tiny Omnipod 5 Pod for an Elf on the Shelf, printed at 0.5 in (12.7 mm) long.
No logo or branding is modelled.

![preview](preview.png)

| File | What it is |
| --- | --- |
| `omnipod_5_mini.stl` | The Pod, 12.7 x 9.5 x 3.5 mm |
| `omnipod_5.py` | Parametric source. Edit the constants at the top and run `python omnipod_5.py` (needs numpy, trimesh, manifold3d) |

The shape is modelled at the published real size, 1.53 x 2.05 x 0.57 in
(39 x 52 x 14.5 mm), then scaled down uniformly so the long side is
`PRINT_LENGTH` (0.5 in). Set `PRINT_LENGTH = 52` for a life-size Pod. The
plan-view taper, sloped top, edge rounding and cannula window are estimated
from photos. At this size the window recess is held at 0.4 mm deep so it
still shows up in print.

## Printing on a Bambu A1 mini

- Print flat side down, no supports needed.
- Use 0.08 mm or 0.12 mm layers; the whole part is only about 3.5 mm tall,
  so fine layers make the rounded top look smooth.
- Use 100% infill (or 3+ walls); a part this small is basically all wall anyway.
- Turn on "Slow down for better layer cooling" (on by default) so the tiny top
  layers have time to cool. Printing two or three at once also helps cooling.
- A brim is optional. The base is about 12 x 9 mm, which normally sticks fine
  on the textured or smooth PEI plate.
- Lift it off with a fingernail or thin scraper once the plate cools.
