"""Small exact proof checks and school models. Inputs are trusted math objects."""
from dataclasses import dataclass
from fractions import Fraction
from itertools import product
from math import comb

import sympy as sp


def _integer(n):
    if isinstance(n, bool) or not isinstance(n, (int, sp.Integer)):
        raise ValueError("Cần một số nguyên.")
    return int(n)


def _polynomial(expr, variables, domain=sp.QQ):
    if not variables or not all(isinstance(v, sp.Symbol) for v in variables):
        raise ValueError("Khai báo các biến đa thức bằng Symbol.")
    if isinstance(expr, bool) or not isinstance(expr, (int, Fraction, sp.Expr)):
        raise ValueError("Cần biểu thức toán học chính xác.")
    if isinstance(expr, sp.Expr) and expr.has(sp.Float):
        raise ValueError("Dùng Rational thay cho số gần đúng.")
    try:
        return sp.Poly(expr, *variables, domain=domain)
    except (sp.PolynomialError, sp.CoercionFailed) as exc:
        raise ValueError(f"Cần đa thức trên {domain} theo các biến đã khai báo.") from exc


@dataclass(frozen=True)
class Induction:
    base_error: sp.Expr
    step_error: sp.Expr

    @property
    def proved(self):
        return self.base_error == 0 and self.step_error == 0


def check_sum(term, formula, n, start=1) -> Induction:
    """Check sum from k=start through n of term(k) = formula(n) over QQ[n]."""
    start = _integer(start)
    f = _polynomial(term, (n,))
    s = _polynomial(formula, (n,))
    return Induction(s.eval(start) - f.eval(start),
                     (s.shift(1) - s - f.shift(1)).as_expr())


def check_squares(gap, terms, variables) -> bool:
    """Check gap = sum(weight * p**2) on R^d, rational weights and polynomials."""
    variables = tuple(variables)
    remainder = _polynomial(gap, variables)
    for weight, expr in terms:
        if isinstance(weight, bool) or not isinstance(weight, (int, Fraction, sp.Rational)):
            raise ValueError("Hệ số phải là số hữu tỉ chính xác.")
        if weight < 0:
            raise ValueError("Bình phương đi cùng hệ số âm không chứng minh được dấu.")
        square = _polynomial(expr, variables) ** 2
        remainder -= square.mul_ground(sp.Rational(weight))
    return remainder.is_zero


def remainders(expr, n, modulus) -> tuple[int, ...]:
    """One row per residue class. Only valid for integer coefficients."""
    m = _integer(modulus)
    if m < 2:
        raise ValueError("Chọn môđun nguyên từ 2 trở lên.")
    f = _polynomial(expr, (n,), domain=sp.ZZ)
    return tuple(int(f.eval(k)) % m for k in range(m))


def logic_counterexample(names, claim):
    """First falsifying valuation or None after exhausting all Boolean tuples."""
    names = tuple(names)
    if len(set(names)) != len(names):
        raise ValueError("Mỗi biến mệnh đề cần tên riêng.")
    for values in product((False, True), repeat=len(names)):
        result = claim(*values)
        if not isinstance(result, bool):
            raise ValueError("Mệnh đề phải trả về True hoặc False.")
        if not result:
            return dict(zip(names, values))
    return None


def nonadjacent(n, k, *, circle=False) -> int:
    """Choose k labelled positions with no two neighbours on a line or circle."""
    n, k = _integer(n), _integer(k)
    if min(n, k) < 0:
        raise ValueError("Số vị trí và số chỗ chọn phải không âm.")
    if k == 0:
        return 1
    if k > (n + 1) // 2:
        return 0
    if circle and n > 1:
        if k > n // 2:
            return 0
        # Split according to whether position 1 is used.
        return comb(n-k, k) + comb(n-k-1, k-1)
    return comb(n-k+1, k)


def balance(principal, rate, periods, deposit=0, *, due=False) -> Fraction:
    """Constant per-period compound rate. Deposit at end, or start if due=True."""
    periods = _integer(periods)
    p, r, d = (Fraction(str(x)) for x in (principal, rate, deposit))
    if min(p, d, periods) < 0 or r <= -1:
        raise ValueError("Cần số tiền và số kỳ không âm, tỉ lệ mỗi kỳ lớn hơn −1.")
    factor = (1+r)**periods
    annuity = (factor-1)/r if r else periods
    return p*factor + d*annuity*((1+r) if due else 1)


def mixture(parts) -> Fraction:
    """Mass fraction with no reaction, evaporation or loss of material."""
    total = solute = Fraction(0)
    for mass, concentration in parts:
        mass, concentration = Fraction(str(mass)), Fraction(str(concentration))
        if mass < 0 or not 0 <= concentration <= 1:
            raise ValueError("Khối lượng không âm và nồng độ theo khối lượng thuộc [0, 1].")
        total += mass
        solute += mass * concentration
    if not total:
        raise ValueError("Tổng khối lượng phải dương.")
    return solute / total
