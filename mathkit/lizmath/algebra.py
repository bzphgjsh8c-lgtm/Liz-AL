"""Exact checks for real equations. Inputs are trusted SymPy objects, never text."""
from dataclasses import dataclass
from typing import Iterable

import sympy as sp


def exact(value: int | sp.Expr) -> sp.Expr:
    if type(value) is int:
        return sp.Integer(value)
    if not isinstance(value, sp.Expr) or value.has(sp.Float):
        raise TypeError("Dùng số nguyên hoặc biểu thức SymPy chính xác.")
    return value


def polynomial(expr: int | sp.Expr, x: sp.Symbol) -> sp.Poly:
    """Restrict sign and completeness checks to rational-coefficient polynomials."""
    if not isinstance(x, sp.Symbol):
        raise TypeError("Biến phải là Symbol.")
    expr = exact(expr)
    if not expr.is_polynomial(x):
        raise ValueError("Cần đa thức theo một biến.")
    try:
        return sp.Poly(expr, x, domain=sp.QQ)
    except (sp.PolynomialError, sp.polys.polyerrors.CoercionFailed) as exc:
        raise ValueError("Cần hệ số hữu tỉ, không còn tham số tự do.") from exc


@dataclass(frozen=True)
class RootAudit:
    accepted: tuple
    rejected: tuple
    unresolved: tuple
    complete: bool | None


def audit_roots(left: int | sp.Expr, right: int | sp.Expr, x: sp.Symbol,
                candidates: Iterable[int | sp.Expr], *, domain: sp.Set = sp.S.Reals) -> RootAudit:
    """Substitute into both original sides. Supply ALL original domain constraints.

    complete concerns the list as submitted. True requires an independently
    reproduced finite root set for a nonzero rational-coefficient polynomial.
    None means that this checker made no decision on completeness.
    """
    left, right = exact(left), exact(right)
    if not isinstance(x, sp.Symbol) or not isinstance(domain, sp.Set):
        raise TypeError("Truyền một Symbol và tập xác định SymPy.")
    if domain.has(sp.Float):
        raise TypeError("Biên miền xác định phải chính xác.")
    accepted, rejected, unresolved = [], [], []
    for value in dict.fromkeys(exact(v) for v in candidates):
        membership = domain.contains(value)
        if value.is_real is False or membership is sp.S.false:
            rejected.append(value)
            continue
        if value.is_real is not True or membership is not sp.S.true:
            unresolved.append(value)
            continue
        lhs, rhs = left.subs(x, value), right.subs(x, value)
        if any(side.is_real is False or side.has(sp.nan, sp.zoo, sp.oo, -sp.oo)
               for side in (lhs, rhs)):
            rejected.append(value)
        elif lhs.is_real is not True or rhs.is_real is not True:
            unresolved.append(value)
        else:
            same = sp.simplify(lhs - rhs).is_zero
            if same is None:
                unresolved.append(value)
            else:
                (accepted if same else rejected).append(value)
    complete = False if rejected else None
    if not rejected and not unresolved and not domain.free_symbols:
        try:
            p = polynomial(left, x) - polynomial(right, x)
        except ValueError:
            pass
        else:
            if not p.is_zero:
                expected = sp.FiniteSet(*p.real_roots()).intersect(domain)
                matches = sp.Eq(expected, sp.FiniteSet(*accepted))
                if matches is sp.S.true or matches is sp.S.false:
                    complete = bool(matches)
    return RootAudit(tuple(accepted), tuple(rejected), tuple(unresolved), complete)


def quadratic_cases(a: int | sp.Expr, b: int | sp.Expr, c: int | sp.Expr,
                    m: sp.Symbol) -> dict[str, sp.Set]:
    """Real m yielding zero, one, two or infinitely many distinct real x roots.

    Equation a(m)x²+b(m)x+c(m)=0 with rational polynomial coefficients in m.
    """
    pa, pb, pc = (polynomial(v, m) for v in (a, b, c))

    def region(p, op):
        if p.is_zero:
            return sp.S.Reals if op == "==" else sp.S.EmptySet
        return sp.Union(*sp.solve_poly_inequality(p, op))

    za, zb, zc = (region(p, "==") for p in (pa, pb, pc))
    quadratic = sp.S.Reals - za
    d = pb**2 - 4 * pa * pc
    return {
        "none": ((za & zb) - zc) | (quadratic & region(d, "<")),
        "one": (za - zb) | (quadratic & region(d, "==")),
        "two": quadratic & region(d, ">"),
        "infinite": za & zb & zc,
    }


def progression(first: int | sp.Expr, step: int | sp.Expr, n: int, *,
                geometric: bool = False) -> tuple[sp.Expr, sp.Expr]:
    """Return term n and the sum of terms 1..n. No division by a variable."""
    if type(n) is not int or n < 1:
        raise ValueError("Chỉ số bắt đầu từ 1.")
    first, step = exact(first), exact(step)
    if not geometric:
        term = first + (n - 1) * step
        return term, n * (first + term) / 2
    # Binary doubling also works at q=0 or q=1 and for symbolic ratios.
    power, total = sp.S.One, sp.S.Zero
    for digit in bin(n)[2:]:
        total *= 1 + power
        power *= power
        if digit == "1":
            total += power
            power *= step
    return first * step**(n - 1), first * total
