"""One algebra exercise, logical check, or fault per test item."""
import pytest
import sympy as sp

from lizmath.algebra import audit_roots, progression, quadratic_cases

x, m = sp.symbols("x m", real=True)
R = sp.S.Reals


@pytest.mark.answer
def test_set_difference():
    assert sp.Interval(-2, 3) - sp.Interval(0, 4) == sp.Interval.Ropen(-2, 0)


@pytest.mark.reasoning
def test_contrapositive():
    p, q = sp.symbols("P Q")
    assert sp.Implies(p, q).equals(sp.Implies(~q, ~p))


@pytest.mark.reasoning
def test_factor_polynomial():
    assert sp.expand((x - 2)**2 * (x + 1)) == x**3 - 3*x**2 + 4


@pytest.mark.answer
def test_roots_with_multiplicity():
    got = audit_roots((x-1)**2*(x+3), 0, x, [-3, 1, 1])
    assert got.complete is True and got.accepted == (-3, 1)


@pytest.mark.answer
def test_no_real_roots():
    assert audit_roots(x**2, -1, x, []).complete is True


@pytest.mark.detection
def test_dividing_by_x_misses_zero():
    result = audit_roots(x**2, x, x, [1])
    assert result.accepted == (1,) and result.complete is False


@pytest.mark.detection
def test_cancelled_denominator_needs_original_domain():
    result = audit_roots(x + 1, 2, x, [1], domain=R - sp.FiniteSet(1))
    assert result.rejected == (1,)


@pytest.mark.detection
def test_pole_on_both_sides():
    assert audit_roots(1/x, 2/x, x, [0]).rejected == (0,)


@pytest.mark.detection
def test_squaring_can_add_roots():
    result = audit_roots(sp.sqrt(x+2), x, x, [-1, 2])
    assert result.rejected == (-1,) and result.accepted == (2,)


@pytest.mark.detection
def test_symbolic_unknown():
    result = audit_roots(m*x, 0, x, [1])
    assert result.unresolved == (1,) and result.complete is None


@pytest.mark.detection
def test_avoid_false_completeness():
    result = audit_roots(sp.sin(x), 0, x, [0, sp.pi])
    assert len(result.accepted) == 2 and result.complete is None


@pytest.mark.answer
def test_absolute_value():
    assert sp.solveset(sp.Abs(2*x + 1) - 5, x, R) == sp.FiniteSet(-3, 2)


@pytest.mark.answer
def test_rational_inequality():
    result = sp.solve_univariate_inequality((x+1)/(x-2) <= 0, x, relational=False)
    assert result == sp.Interval.Ropen(-1, 2)


@pytest.mark.answer
def test_linear_system():
    assert sp.linsolve([2*x + m - 8, x - m - 1], (x, m)) == sp.FiniteSet((3, 2))


@pytest.mark.answer
def test_quadratic_parameter():
    cases = quadratic_cases(m, 2, 1, m)
    assert cases == {
        "none": sp.Interval.open(1, sp.oo), "one": sp.FiniteSet(0, 1),
        "two": sp.Interval.open(-sp.oo, 1) - sp.FiniteSet(0), "infinite": sp.S.EmptySet,
    }


@pytest.mark.reasoning
def test_linear_degree_drop():
    cases = quadratic_cases(0, m-1, 0, m)
    assert cases["infinite"] == sp.FiniteSet(1) and cases["one"] == R - sp.FiniteSet(1)


@pytest.mark.reasoning
def test_parameter_partition():
    a, b, c = m-1, m, 0
    cases = quadratic_cases(a, b, c, m)
    # Compare each open region and exceptional value against direct substitution.
    for value in (-2, 0, sp.Rational(1, 2), 1, 3):
        count = len(sp.solveset((a*x**2+b*x+c).subs(m, value), x, R))
        assert [key for key, region in cases.items() if value in region] == [
            ("none", "one", "two")[count]]


@pytest.mark.detection
def test_unsupported_parameter_domain():
    with pytest.raises(ValueError):
        quadratic_cases(1/m, m, 0, m)


@pytest.mark.detection
def test_exponential_domain():
    assert audit_roots(sp.log(x-1) + sp.log(x+1), sp.log(3), x, [-2, 2],
                       domain=sp.Interval.open(1, sp.oo)).rejected == (-2,)


@pytest.mark.answer
def test_decreasing_exponential():
    region = sp.solve_univariate_inequality(sp.Rational(1, 2)**x >= 4, x, relational=False)
    assert region.start == -sp.oo and sp.expand_log(region.end) == -2 and not region.right_open


@pytest.mark.answer
def test_trig_complete_period():
    assert sp.solveset(sp.sin(x) - sp.Rational(1, 2), x, sp.Interval.Ropen(0, 2*sp.pi)) == (
        sp.FiniteSet(sp.pi / 6, 5*sp.pi / 6))


@pytest.mark.reasoning
def test_arithmetic_sum_by_reversal():
    term, total = progression(3, 4, 15)
    assert term == 59 and total == sum(range(3, 60, 4))


@pytest.mark.answer
@pytest.mark.parametrize("ratio,last,total", [(0, 0, 2), (1, 2, 10), (-2, 32, 22)])
def test_geometric_progression(ratio, last, total):
    assert progression(2, ratio, 5, geometric=True) == (last, total)


@pytest.mark.detection
def test_invalid_index():
    with pytest.raises(ValueError):
        progression(2, 1, 0)


@pytest.mark.reasoning
def test_inequality_square_certificate():
    # For x > 0, x+1/x-2 is the square (x-1)^2 divided by x.
    assert sp.cancel(x + 1/x - 2 - (x-1)**2/x) == 0
    assert (x + 1/x).subs(x, 1) == 2


@pytest.mark.answer
def test_complex_modulus():
    assert abs((3 + 4*sp.I)/(1-sp.I)) == 5*sp.sqrt(2)/2


@pytest.mark.detection
@pytest.mark.parametrize("value", ["1", 1.0, sp.Float(1)])
def test_reject_text_and_rounded_values(value):
    with pytest.raises(TypeError):
        audit_roots(x, 1, x, [value])
