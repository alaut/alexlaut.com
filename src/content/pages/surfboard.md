---
title: 'Implicit Surfboard'
kind: 'project'
date: 2025-04-13
description: 'A surfboard shape defined by an implicit function, previewed in 3D and cut as a laser-cut rib-and-stringer frame.'
repo: 'https://github.com/alaut/surfboard'
updated: 2026-12-23
---

Implicit Surfboard defines a surfboard as the region $F(x, y, z) < 0$ of an implicit function, previews it in 3D with a slider per parameter, and cuts it as a laser-cut frame: ribs cross-lapped onto a stringer that carries the rocker, skinned afterwards. The input is one Python file per design with the shape and fabrication parameters. The outputs are an HTML 3D view and DXF cut sheets. 3D views, rotate and zoom by touch: [shorty](/surfboard/designs/shorty.html), [longboard](/surfboard/designs/longboard.html). Source: [github.com/alaut/surfboard](https://github.com/alaut/surfboard).

Fig. 1 shows the cross-section of the board along its length.

<figure>
<img src="/assets/surfboard/xy.gif" alt="Animated cross-sections of the surfboard in the x-y plane, in inches">
<figcaption>

**Fig. 1.** Cross-sections of the board in the $(x, y)$ plane, in inches, animated along its length.

</figcaption>
</figure>

## Layout

| folder     | contents                                                                                                                      |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------- |
| `tools/`   | `board.py` shape, `cut.py` sections, cross-laps, dovetail splits, nesting and DXF, `view.py` sliders, frame view and HTML export, `stl.py` sections of imported meshes |
| `designs/` | one executable file per board: shape and fabrication parameters                                                               |
| `tests/`   | dimensions, ellipsoid volume and area, slot mating, DXF round trip                                                            |
| `legacy/`  | earlier parametric-surface version                                                                                            |

## Usage

```
pip install -r requirements.txt
python -m designs.shorty   # shorty.html, sliders, frame view, shorty.0.dxf
python -m tests.test_cut
```

Fig. 2 shows the cut sheet for the shorty.

<figure>
<img src="/assets/surfboard/sheet.png" alt="Laser-cut sheet with eleven labeled ribs and a two-piece stringer">
<figcaption>

**Fig. 2.** Cut sheet for the shorty on a 44″ × 30″ bed, layers `CUT` and `ENGRAVE`: ribs R0–R10 with stringer slots, and the stringer in two parts, S0 and S1, joined by a dovetail.

</figcaption>
</figure>

## Earlier versions

An earlier layout cut the board as stacked slices (Fig. 3). An earlier version defined the shape by parametric surfaces: [legacy](https://github.com/alaut/surfboard/tree/master/legacy).

<figure>
<img src="/assets/surfboard/image.png" alt="DXF viewer showing many board slices nested in columns">
<figcaption>

**Fig. 3.** Earlier stacked-slice layout, `board.dxf`, in a DXF viewer.

</figcaption>
</figure>
