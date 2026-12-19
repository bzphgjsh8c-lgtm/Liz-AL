"""Exact school calculus on stated real intervals. Robustly reject unsupported cases."""
from dataclasses import dataclass

import sympy as sp
from sympy.calculus.util import continuous_domain

from .algebra import exact, polynomial


def interval(lo, hi):
    lo, hi = exact(lo), exact(hi)
    if not (lo.is_Rational and hi.is_Rational and lo < hi):
        raise ValueError("Cần hai cận hữu tỉ hữu hạn theo thứ tự tăng.")
    return sp.Interval(lo, hi)


def primitive_check(f: sp.Expr, candidate: sp.Expr, x: sp.Symbol,
                    lo: int | sp.Expr, hi: int | sp.Expr) -> bool | None:
    """Sufficient symbolic check on an OPEN interval of smooth elementary expressions.

    Disallow non-smooth constructs. Unknown symbolic identities return None.
    """
    f, candidate = exact(f), exact(candidate)
    region = interval(lo, hi).interior
    if not isinstance(x, sp.Symbol) or x.is_real is not True:
        raise ValueError("Cần biến thực.")
    if (f.free_symbols | candidate.free_symbols) - {x}:
        raise ValueError("Thay các tham số trước khi kiểm tra.")
    if any(expr.has(sp.I) or expr.is_real is False for expr in (f, candidate)):
        return None
    if any(func.func not in (sp.sin, sp.cos, sp.tan, sp.log, sp.exp)
           for expr in (f, candidate) for func in expr.atoms(sp.Function)):
        return None
    # Fractional powers can hide cusps, e.g. sqrt(x**2), with undefined slopes.
    if any(not power.exp.is_Integer and not power.base.is_positive
           for power in candidate.atoms(sp.Pow)):
        return None
    derivative = sp.diff(candidate, x)
    try:
        for expr in (f, candidate, derivative):
            if region.is_subset(continuous_domain(expr, x, sp.S.Reals)) is not True:
                return None
    except NotImplementedError:
        return None
    residual = sp.simplify(derivative - f)
    if residual.is_zero is True:
        return True
    if residual.is_rational_function(x):
        return False
    return None


def _cuts(p: sp.Poly, bounds: sp.Interval) -> tuple:
    if p.is_zero:
        return bounds.start, bounds.end
    roots = (r for r in p.real_roots() if r in bounds.interior)
    return (bounds.start, *dict.fromkeys(roots), bounds.end)


def area_between(f: sp.Expr, g: sp.Expr, x: sp.Symbol, lo, hi) -> sp.Expr:
    """Area between two rational polynomials, split at all distinct real intersections."""
    difference = polynomial(f, x) - polynomial(g, x)
    cuts = _cuts(difference, interval(lo, hi))
    integral = difference.integrate()
    return sp.simplify(sum(abs(integral.eval(b) - integral.eval(a))
                           for a, b in zip(cuts, cuts[1:])))


@dataclass(frozen=True)
class Extrema:
    minimum: sp.Expr
    maximum: sp.Expr
    samples: tuple


def extrema(f: sp.Expr, x: sp.Symbol, lo, hi) -> Extrema:
    """Compare critical and boundary values on a CLOSED rational interval."""
    p = polynomial(f, x)
    points = _cuts(p.diff(), interval(lo, hi))
    samples = tuple((t, sp.simplify(p.eval(t))) for t in points)
    values = [v for _, v in samples]
    return Extrema(sp.Min(*values), sp.Max(*values), samples)
