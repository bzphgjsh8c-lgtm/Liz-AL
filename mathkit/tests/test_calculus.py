"""Exact school calculus, cross-checked against numerical and geometric results."""
import mpmath as mp
import pytest
import sympy as sp
from scipy.optimize import minimize_scalar

from lizmath.calculus import area_between, extrema, primitive_check

x = sp.Symbol("x", real=True)


@pytest.mark.reasoning
def test_removable_hole():
    f = (x**2-1)/(x-1)
    assert sp.limit(f, x, 1) == 2 and f.subs(x, 1) == sp.nan


@pytest.mark.detection
def test_one_sided_limit_not_enough():
    f = sp.Abs(x)/x
    assert (sp.limit(f, x, 0, dir="-"), sp.limit(f, x, 0, dir="+")) == (-1, 1)


@pytest.mark.answer
def test_slope():
    assert sp.diff(sp.sin(x**2), x).subs(x, sp.sqrt(sp.pi)) == -2*sp.sqrt(sp.pi)


@pytest.mark.reasoning
def test_increasing_intervals():
    f = x**3 - 3*x
    assert sp.solve_univariate_inequality(f.diff(x) > 0, x, relational=False) == (
        sp.Interval.open(-sp.oo, -1) | sp.Interval.open(1, sp.oo))


@pytest.mark.detection
def test_stationary_not_extremum():
    values = extrema(x**3, x, -1, 1)
    assert (0, 0) in values.samples and values.minimum < 0 < values.maximum


@pytest.mark.answer
def test_constant_function():
    values = extrema(4, x, -3, 2)
    assert values.minimum == values.maximum == 4


@pytest.mark.detection
def test_boundary_value():
    values = extrema(4*x - x**2, x, 0, 1)
    assert values.maximum == 3


@pytest.mark.answer
def test_asymptotes():
    f = (x**2+1)/(x-1)
    assert sp.limit(f, x, 1, dir="+") == sp.oo
    assert sp.limit(f - (x+1), x, sp.oo) == 0


@pytest.mark.answer
def test_intersection_parabola_line():
    assert sp.solveset(x**2 - x - 2, x, sp.S.Reals) == sp.FiniteSet(-1, 2)


@pytest.mark.answer
def test_primitive():
    assert primitive_check(1/x, sp.log(x) + 3, x, 0, 4) is True


@pytest.mark.detection
def test_primitive_across_pole():
    assert primitive_check(1/x, sp.log(x), x, -1, 1) is None


@pytest.mark.detection
def test_missing_chain_factor():
    assert primitive_check(2*x, x**2/2, x, -1, 1) is False


@pytest.mark.reasoning
def test_quadrature_is_cross_check_only():
    f = sp.exp(-x)
    assert sp.integrate(f, (x, 0, 1)) == 1 - sp.exp(-1)
    with mp.workdps(45):
        estimate = mp.quad(lambda u: mp.exp(-u), [0, 1])
        assert abs(estimate - (1 - mp.exp(-1))) < mp.mpf("1e-40")


@pytest.mark.detection
def test_area_split_at_zero():
    assert sp.integrate(x, (x, -2, 2)) == 0
    assert area_between(x, 0, x, -2, 2) == 4


@pytest.mark.answer
def test_area_tangency():
    assert area_between(x**2, 0, x, -1, 1) == sp.Rational(2, 3)


@pytest.mark.answer
def test_identical_curves():
    assert area_between(x, x, x, -3, 2) == 0


@pytest.mark.reasoning
def test_volume_revolution_of_triangle_is_cone():
    radius = 2*x/3
    assert sp.integrate(sp.pi * radius**2, (x, 0, 3)) == sp.pi*2**2*3/3


@pytest.mark.reasoning
def test_box_optimization():
    # A 12 cm square becomes an open box with side flaps of width x.
    volume = x*(12 - 2*x)**2
    values = extrema(volume, x, 0, 6)
    numerical = minimize_scalar(lambda v: -v*(12-2*v)**2, bounds=(0, 6), method="bounded")
    assert numerical.success and abs(numerical.x - 2) < 1e-5
    assert (2, 128) in values.samples and values.maximum == 128


@pytest.mark.detection
def test_non_polynomial_area():
    with pytest.raises(ValueError):
        area_between(1/x, x, x, -1, 2)


@pytest.mark.detection
def test_reversed_bounds():
    with pytest.raises(ValueError):
        extrema(x**2, x, 1, -1)
