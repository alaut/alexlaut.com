---
title: 'apres'
kind: 'project'
description: 'Reconstructs the mechanical aperture of an accelerator from CAD meshes of its vacuum chamber by ray casting.'
repo: 'https://github.com/alaut/apres'
updated: 2026-12-24
---

apres (**AP**erture **RE**construction **S**uite) is a Python package that reconstructs the mechanical aperture of a ring or linac from the CAD model of its beamline. It reads triangulated surface meshes (STL), maps them to coordinates along a curved reference orbit, casts rays outward from the orbit, and keeps the first face that each ray hits, found with the [signed-volume intersection test](/apres/ray_casting) of Segura and Feito. The output is the aperture boundary against path length, saved as a NumPy array next to each mesh file. When hardware is added or replaced in the CAD model, a new run updates the aperture. Source: [github.com/alaut/apres](https://github.com/alaut/apres).

## Usage

`Aperture` loads a list of STL files into its `tri` attribute.

```python
from glob import glob

from apres.apres import Aperture

files = glob('*.stl')[:5]
ps = Aperture(files)
```

For a ring, the reference orbit is set by its radius $R_0(\phi)$ about `origin` as a function of the azimuth $\phi$. The `radius` method of `IrregularRoundedPolygon` in `apres.shapes` returns $R_0(\phi)$ for the CERN PS, whose bends are separated by straight sections of two lengths; [Rounded Regular Polygon](/notes/synchrotron_geometry) derives the case of identical straight sections. Lengths are in mm.

```python
from apres.shapes import IrregularRoundedPolygon

ps.reference = IrregularRoundedPolygon().radius
ps.origin = (0, 0, 1260)
```

`show` plots the mesh vertices (Fig. 1).

```python
ps.show()
```

<figure>
<img src="/assets/apres/ps_cartesian.png" alt="Plan view of mesh vertices from several STL files of the PS, each file in a different color">
<figcaption>

**Fig. 1.** Mesh vertices of the loaded STL files in Cartesian coordinates, in mm, one color per file.

</figcaption>
</figure>

`linearize` subtracts the origin and maps each vertex to the horizontal and vertical offsets $(h, v)$ from the reference orbit and the path length $s$ along it, stored in place of $(x, y, z)$. Fig. 2 shows the result projected on the transverse plane.

```python
ps.linearize()
ps.show()
```

<figure>
<img src="/assets/apres/ps_linearized.png" alt="Mesh vertices projected on the transverse plane after linearization, showing the beam pipe, magnets and supports">
<figcaption>

**Fig. 2.** The meshes of Fig. 1 after `linearize`, projected on the transverse plane: horizontal offset $h$ (abscissa) and vertical offset $v$ (ordinate) from the reference orbit, in mm.

</figcaption>
</figure>

`inflate` casts `nth` rays in the transverse plane from the reference orbit at each of `nz` positions in $s$ and keeps the nearest intersection of each ray with the mesh. Larger `nth` and `nz` give a finer reconstruction. `plot_aperture` plots the intersections over the mesh (Fig. 3).

```python
ps.nth = 8
ps.nz = 1000
ps.inflate()

ps.plot_aperture()
```

<figure>
<img src="/assets/apres/ps_aperture.png" alt="Horizontal and vertical aperture against path length for four mesh files, with ray intersections drawn as colored lines over the black mesh">
<figcaption>

**Fig. 3.** Reconstructed aperture of the meshes of Fig. 1 against path length $s$: horizontal (top) and vertical (bottom), in mm. Black: mesh edges. Colored lines: ray intersections, one color per ray direction.

</figcaption>
</figure>

The reconstruction resolves local features such as bellows and pump-out ports (Fig. 4).

<figure>
<img src="/assets/apres/bellows.png" alt="Detail of the horizontal and vertical aperture over about 400 mm of path length, showing a local widening">
<figcaption>

**Fig. 4.** Detail of the aperture near $s = 14.3$ m: horizontal (top) and vertical (bottom), in mm.

</figcaption>
</figure>

`inflate` saves the intersections of each mesh next to its STL file, as `<file>.npy` with `<file>` the STL file name. Fig. 5 shows the aperture of the full PS and Fig. 6 a section of it.

<figure>
<img src="/assets/apres/ps_aperture.full.png" alt="Horizontal and vertical aperture of the full PS against path length">
<figcaption>

**Fig. 5.** Reconstructed aperture of the full PS against path length $s$ over the 628 m circumference: horizontal (top) and vertical (bottom), in mm.

</figcaption>
</figure>

<figure>
<img src="/assets/apres/ps_aperture.full.zoom.png" alt="Detail of the full PS aperture between 17 and 52 m of path length">
<figcaption>

**Fig. 6.** Detail of Fig. 5 for $s$ = 17–52 m.

</figcaption>
</figure>
