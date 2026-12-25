---
title: 'Signed-Volume Segment–Triangle Intersection'
kind: 'sub'
date: 2021-04-23
parent: 'apres'
order: 1
description: 'Segment-triangle intersection test by signed tetrahedron volumes, as used by apres to cast rays onto vacuum-chamber meshes.'
updated: 2026-12-24
---

[apres](/apres) finds where rays cast from the reference orbit meet the triangular faces of a vacuum-chamber mesh. This page gives the intersection test of Segura and Feito [1], which decides intersection from the signs of tetrahedron volumes: the definition of rays and faces, the intersection condition, and the intersection point. The function `intersect_line_triangle` in `apres.algorithms` evaluates it for arrays of rays and faces.

## Rays and faces

Each ray is the segment from $q_1$ to $q_2$. Ray $k$ is stored as the matrix whose rows are its end points,

$$
q_k = \begin{bmatrix}
q_{1,x} & q_{1,y} & q_{1,z}\\
q_{2,x} & q_{2,y} & q_{2,z}
\end{bmatrix}_k
\tag{1}
$$

so that $n_r$ rays form an array of shape $2 \times 3 \times n_r$. Face $k$ is the triangle with vertices $p_1$, $p_2$, $p_3$,

$$
p_k = \begin{bmatrix}
p_{1,x} & p_{1,y} & p_{1,z}\\
p_{2,x} & p_{2,y} & p_{2,z}\\
p_{3,x} & p_{3,y} & p_{3,z}
\end{bmatrix}_k
\tag{2}
$$

and $n_t$ faces form an array of shape $3 \times 3 \times n_t$.

## Signed volumes

The signed volume $V(a, b, c, d)$ of the tetrahedron with vertices $a$, $b$, $c$, $d$ is

$$
\begin{aligned}
V &= \tfrac{1}{6}\,(d - a)\cdot m\\
m &= (b - a)\times(c - a)
\end{aligned}
\tag{3}
$$

Its sign gives the side of the plane through $a$, $b$, $c$ on which $d$ lies. Five such volumes classify a ray and a face (Fig. 1):

$$
\begin{aligned}
s_1 &= \operatorname{sgn} V(q_1, p_1, p_2, p_3)\\
s_2 &= \operatorname{sgn} V(q_2, p_1, p_2, p_3)\\
s_3 &= \operatorname{sgn} V(q_1, q_2, p_1, p_2)\\
s_4 &= \operatorname{sgn} V(q_1, q_2, p_2, p_3)\\
s_5 &= \operatorname{sgn} V(q_1, q_2, p_3, p_1)
\end{aligned}
\tag{4}
$$

<figure>
<img src="/assets/apres/moller_trumbore.drawio.svg" alt="Two diagrams of a segment q1 q2 and a triangle p1 p2 p3, one where the segment passes through the triangle and one where it misses, with dashed edges forming tetrahedra">
<figcaption>

**Fig. 1.** Segment $q_1q_2$ (solid red) and triangle $p_1p_2p_3$ (green), intersecting (left) and non-intersecting (right). Dashed lines from $q_1$ (blue) and $q_2$ (dark red) to the vertices outline the tetrahedra of (4).

</figcaption>
</figure>

## Intersection condition

The segment intersects the face if

$$
s_1 \neq s_2, \quad s_3 = s_4 = s_5 .
\tag{5}
$$

The first condition places $q_1$ and $q_2$ on opposite sides of the plane of the face. The second requires the line through $q_1$ and $q_2$ to pass all three edges of the face with the same orientation, that is, through its interior. Condition (5) is the test of [1]. It is equivalent to the test of Möller and Trumbore [2], which solves for the barycentric coordinates of the crossing point: by Cramer's rule, the parameter $t$ along the segment and the barycentric coordinates $u$, $v$ of the crossing point are ratios of the same scalar triple products, and $0 \le t \le 1$, $u \ge 0$, $v \ge 0$, $u + v \le 1$ reduce to (5).

## Intersection point

The segment crosses the plane of the face at

$$
q_0 = q_1 + t\,(q_2 - q_1)
\tag{6}
$$

with

$$
\begin{aligned}
t &= \frac{(p_1 - q_1)\cdot n}{(q_2 - q_1)\cdot n}\\
n &= (p_2 - p_1)\times(p_3 - p_1)
\end{aligned}
\tag{7}
$$

where $n$ is normal to the face. When a ray crosses several faces, apres keeps the intersection with the smallest $t$, the one nearest $q_1$.

## Examples

Fig. 2 shows rays cast from the center of a spherical shell, and Fig. 3 rays cast through a more complex mesh.

<figure>
<img src="/assets/apres/shell.png" alt="Red rays cast radially from the center of a translucent spherical shell mesh, with markers at the intersections">
<figcaption>

**Fig. 2.** Rays (red) cast from the center of a spherical-shell mesh, with the intersected faces and intersection points marked.

</figcaption>
</figure>

<figure>
<img src="/assets/apres/volute.png" alt="Red rays cast from a point inside a volute-shaped mesh">
<figcaption>

**Fig. 3.** Rays (red) cast from a point inside a volute mesh.

</figcaption>
</figure>

## References

1. R. J. Segura and F. R. Feito, "Algorithms to test ray-triangle intersection. Comparative study," *J. WSCG*, vol. 9, no. 1–3, 2001. [Online]. Available: [otik.uk.zcu.cz/handle/11025/15747](https://otik.uk.zcu.cz/handle/11025/15747)
2. T. Möller and B. Trumbore, "Fast, minimum storage ray-triangle intersection," *J. Graph. Tools*, vol. 2, no. 1, pp. 21–28, 1997, doi: [10.1080/10867651.1997.10487468](https://doi.org/10.1080/10867651.1997.10487468).
