---
title: 'Implicit Surfboard'
kind: 'project'
date: 2025-04-13
description: 'A surfboard shape defined by an implicit function, previewed in 3D and cut as a laser-cut rib-and-stringer frame.'
repo: 'https://github.com/alaut/surfboard'
---

A surfboard is defined implicitly by `F(x, y, z) < 0`, previewed in 3D with a slider per parameter, and cut as a laser-cut frame: ribs cross-lapped onto a stringer that carries the rocker, skinned afterwards.

![Rotating surfboard model](/assets/surfboard/xy.gif)

3D, rotate and zoom by touch: [shorty](/surfboard/designs/shorty.html) · [longboard](/surfboard/designs/longboard.html)

| folder     | contents                                                                                                                      |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------- |
| `tools/`   | `board.py` shape, `cut.py` sections, cross-laps, dovetail splits, nesting and DXF, `view.py` sliders, frame view and HTML export, `stl.py` sections of imported meshes |
| `designs/` | one executable file per board: shape and fabrication parameters                                                               |
| `tests/`   | dimensions, ellipsoid volume and area, slot mating, DXF round trip                                                            |
| `legacy/`  | earlier parametric-surface version                                                                                            |

```
pip install -r requirements.txt
python -m designs.shorty   # shorty.html, sliders, frame view, shorty.0.dxf
python -m tests.test_cut
```

Sheet for the shorty, 44″ × 30″ bed, layers `CUT` and `ENGRAVE`:

![Laser-cut sheet layout](/assets/surfboard/sheet.png)

Earlier stacked-slice layout:

![Stacked-slice layout](/assets/surfboard/image.png)

Earlier parametric-surface version: [legacy](https://github.com/alaut/surfboard/tree/master/legacy)
