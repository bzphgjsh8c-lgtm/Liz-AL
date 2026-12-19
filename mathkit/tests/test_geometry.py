"""Each item checks one geometry exercise, counterexample or rendering task."""
from fractions import Fraction

import numpy as np
import pytest
import sympy as sp

from lizmath.geometry import (
    angle, area, circumsphere, conic_residual, cross, distance, dot,
    draw_circumcircle, equation, line_distance, line_plane_angle,
    project, project_line, volume,
)


@pytest.mark.answer
def test_triangle_with_radicals():
    assert area((0, 0), (4, 0), (2, 2*sp.sqrt(3))) == 4*sp.sqrt(3)


@pytest.mark.answer
def test_vertical_line():
    normal, d = equation((2, 1), (2, -3))
    assert normal[1] == 0 and -d/normal[0] == 2


@pytest.mark.answer
def test_circumcircle():
    assert circumsphere((0, 0), (6, 0), (2, 4)) == ((3, 1), 10)


@pytest.mark.answer
def test_foot_on_extension():
    assert project_line((2, 5), (0, 0), (1, 0)) == (2, 0)


@pytest.mark.answer
def test_reflection_in_oblique_line():
    assert project((1, 3), (1, -1), 0, reflect=True) == (3, 1)


@pytest.mark.answer
def test_foot_on_oblique_plane():
    assert project((2, 1, 3), (1, 2, 2), -1) == (1, -1, 1)


@pytest.mark.answer
def test_plane_and_line_angle():
    assert line_plane_angle((0, 1, 1), (0, 0, -1)) == sp.pi/4


@pytest.mark.answer
@pytest.mark.parametrize("a,u,b,v,expected", [
    ((1,0,0), (1,0,0), (2,3,4), (-2,0,0), 5),
    ((1,0,0), (1,0,0), (0,0,3), (0,1,0), 3),
    ((0,0,0), (1,1,1), (2,0,0), (1,-1,-1), 0),
], ids=["parallel", "skew", "intersecting"])
def test_lines(a, u, b, v, expected):
    assert line_distance(a, u, b, v) == expected


@pytest.mark.answer
def test_circumsphere_oblique():
    assert circumsphere((0,0,0), (2,0,0), (0,4,0), (0,0,6)) == ((1,2,3), 14)


@pytest.mark.answer
@pytest.mark.parametrize("p,kind,parameters", [
    ((3,Fraction(16,5)), "ellipse", (5,4)),
    ((5,4), "hyperbola", (3,3)),
    ((2,-4), "parabola", (4,)),
])
def test_point_on_conic(p, kind, parameters):
    assert conic_residual(p, kind, *parameters) == 0


@pytest.mark.reasoning
def test_sine_rule_using_circumcenter():
    # Sides 3, 4 and 5. Verify a/sin(A) = 2R independently of coordinate scale.
    _, radius_squared = circumsphere((0,0), (3,0), (0,4))
    theta = angle((-3,0), (-3,4))
    assert 4/sp.sin(theta) == 2*sp.sqrt(radius_squared)


@pytest.mark.reasoning
def test_cosine_rule_with_obtuse_angle():
    a, b, c = (0,0), (4,0), (-1,1)
    theta = angle(b, c)
    assert theta == 3*sp.pi/4
    assert distance(b,c)**2 == 4**2 + 2 - 2*4*sp.sqrt(2)*sp.cos(theta)
    assert angle(b, c, unoriented=True) == sp.pi/4


@pytest.mark.reasoning
def test_plane_is_perpendicular_and_contains_three_points():
    vertices = [(3,0,0), (0,6,0), (0,0,2)]
    n, d = equation(*vertices)
    assert all(sum(x*y for x,y in zip(n,p)) + d == 0 for p in vertices)
    assert dot(n, (-3,6,0)) == dot(n, (-3,0,2)) == 0


@pytest.mark.reasoning
def test_triangle_against_vector_cross_product():
    base, left, right = (1,1,0), (1,4,3), (5,1,0)
    assert cross((0,3,3), (4,0,0)) == (0,12,-12)
    assert area(base, left, right) == 6*sp.sqrt(2)


@pytest.mark.reasoning
def test_tetrahedron_by_two_methods():
    # S.ABC. Drop S onto the base, compare S_base*h/3 with a determinant.
    a, b, c, s = (0,0,0), (2,0,0), (0,3,0), (1,1,4)
    h = project(s, *equation(a, b, c))
    assert h == (1,1,0)
    assert area(a,b,c)*distance(s,h)/3 == volume(a,b,c,s) == 4
    assert np.isclose(abs(np.linalg.det([b,c,s]))/6, 4)


@pytest.mark.reasoning
def test_reflection_preserves_distance_and_midpoint():
    p, normal, d = (3, 1, -2), (2, -1, 3), -1
    q = project(p, normal, d, reflect=True)
    h = project(p, normal, d)
    assert dot(h, normal) + d == 0
    assert all(i + j == 2*k for i,j,k in zip(p,q,h))
    assert project(q, normal, d, reflect=True) == p


@pytest.mark.detection
@pytest.mark.parametrize("fn,args", [
    (area, ((1,0), (2,0), (3,0))),
    (volume, ((0,0,1), (1,0,1), (0,1,1), (1,1,1))),
    (circumsphere, ((1,0), (1,0), (1,3))),
    (circumsphere, ((1,0), (1,1))),
    (equation, ((1,0), (1,0))),
    (project_line, ((1,2), (1,0), (1,0))),
    (project, ((1,2), (0,0), 1)),
    (angle, ((0,0,0), (0,1,2))),
    (cross, ((1,3), (2,4))),
    (dot, ((2,3), (1,2,3))),
    (distance, ((1,2), (sp.oo,0))),
    (distance, ((1,2), ("3",0))),
    (distance, ((1,2), (sp.Symbol("t"),0))),
    (conic_residual, ((0,0), "ellipse", 2, 3)),
    (conic_residual, ((0,0), "parabola", 0)),
], ids=["collinear", "coplanar", "duplicate", "incomplete", "undefined-line",
        "no-direction", "zero-normal", "zero-vector", "cross-2d", "mixed-dim",
        "infinite", "text", "unknown", "axes-reversed", "degenerate-parabola"])
def test_invalid_geometry(fn, args):
    with pytest.raises(ValueError):
        fn(*args)


@pytest.mark.system
def test_render_geometry(tmp_path):
    from matplotlib.image import imread
    image = imread(draw_circumcircle(tmp_path/"example.png"))
    assert image.shape[:2] == (938, 1680)
    assert np.std(image[:,:,:3]) > .07
