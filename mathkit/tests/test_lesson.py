"""One independently specified answer per original problem in LESSON.md."""
from fractions import Fraction as F
from itertools import combinations

import pytest
import sympy as s

from lizmath.advanced import check_squares, nonadjacent
from lizmath.algebra import audit_roots, quadratic_cases
from lizmath.calculus import extrema, area_between
from lizmath.exam import mcq_answer, check_true_false, check_short
from lizmath.geometry import distance, project
from lizmath.probability import bayes
from lizmath.stats import grouped

pytestmark = pytest.mark.answer
x, m = s.symbols("x m", real=True)


def test_01_radical():
    options = dict(zip("ABCD", [-3, 2, 4, 5], strict=True))
    report = audit_roots(s.sqrt(2*x+8), x, x, options.values())
    assert mcq_answer({k: n in report.accepted for k, n in options.items()}) == "C"
    assert s.solveset(s.sqrt(2*x+8)-x, x, s.S.Reals) == s.FiniteSet(4)


def test_02_parameter():
    cases = quadratic_cases(m-1, -2*m, m+1, m)
    assert cases["one"] == s.FiniteSet(1)
    assert s.expand(((m-1)*x-(m+1))*(x-1)) == s.expand((m-1)*x**2-2*m*x+(m+1))


def test_03_box():
    f = x*(18-2*x)**2
    actual = dict(a=f.subs(x, 2) == 392, b=s.diff(f, x).subs(x, 3) == 0,
                  c=extrema(f, x, 0, 9).maximum == 432, d=f.subs(x, 4) > 432)
    verdict = check_true_false({k: bool(v) for k, v in actual.items()},
                               dict(a=True, b=True, c=True, d=False))
    assert all(verdict.values()) and s.expand(432-f-4*(12-x)*(x-3)**2) == 0


def test_04_distance():
    p, n = (3, -1, 2), (2, -2, 1)
    foot = project(p, n, -5)
    assert distance(p, foot) == s.Rational(5, 3)
    assert check_short(F(5, 3), "1,67", places=2)


def test_05_bayes():
    result = bayes([F(2, 5), F(3, 5)], [F(3, 4), F(1, 3)])
    assert result.posterior[0] == F(30, 30+20) == F(3, 5)


def test_06_grouped():
    data = grouped([0, 10, 20, 30, 40], [3, 7, 8, 2])
    assert data.iqr == F(105, 4) - F(90, 7) == F(375, 28)
    assert check_short(data.iqr, "13,39", places=2)


def test_07_crossing():
    assert area_between(x**3, x, x, -1, 1) == 2*s.integrate(x-x**3, (x, 0, 1)) == s.Rational(1, 2)


def test_08_circle():
    items = (set(c) for c in combinations(range(8), 3))
    brute = sum(all((v+1) % 8 not in c for v in c) for c in items)
    assert nonadjacent(8, 3, circle=True) == brute == 16


def test_09_inequality():
    y = s.Symbol("y", real=True)
    gap = 2*(x**2+y**2) - (x+y)**2
    assert check_squares(gap, [(1, x-y)], (x, y))
    assert s.solveset(gap.subs(y, 10-x), x, s.S.Reals) == s.FiniteSet(5)
    assert s.expand(x**2+(10-x)**2-2*(x-5)**2) == 50


def test_10_growth():
    from lizmath.advanced import balance
    sequence = [100]
    for _ in range(3):
        sequence.append(sequence[-1]*F(11, 10)+20)
    assert balance(100, "0.10", 3, 20) == sequence[-1] == F(1993, 10)
