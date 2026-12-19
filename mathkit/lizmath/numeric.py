"""Independent numerical evidence, never a certificate of existence or completeness."""
from dataclasses import dataclass

import mpmath as mp
import numpy as np


@dataclass(frozen=True)
class Approximation:
    decimal: str
    change: str
    stable: bool


def refine(evaluate, digits=30):
    """Compare two working precisions using a private mpmath context."""
    if type(digits) is not int or not 5 <= digits <= 250:
        raise ValueError("Chọn 5–250 chữ số.")
    ctx = mp.mp.clone()
    results = []
    for ctx.dps in (digits + 10, 2 * digits + 20):
        value = evaluate(ctx)
        if isinstance(value, (float, complex, np.inexact)) or not ctx.isfinite(value) or ctx.im(value):
            raise ValueError("Cần một số thực hữu hạn, tránh tính qua float.")
        results.append(ctx.mpf(value))
    change = abs(results[0] - results[1])
    threshold = max(abs(results[1]), 1) * ctx.power(10, -digits)
    return Approximation(ctx.nstr(results[1], digits), ctx.nstr(change, 4), bool(change <= threshold))


def check_linear(matrix, rhs, candidate, *, tol=1e-10):
    """Numerical check only for finite, reasonably conditioned square systems."""
    arrays = [np.asarray(obj) for obj in (matrix, rhs, candidate)]
    if any(obj.dtype.kind not in "iuf" for obj in arrays):
        raise ValueError("Chỉ kiểm tra hệ thực với dữ liệu số thực.")
    a, b, x = [obj.astype(float, copy=False) for obj in arrays]
    if (a.ndim != 2 or a.shape[0] == 0 or a.shape[0] != a.shape[1]
            or b.shape != (len(a),) or x.shape != b.shape or not 0 < tol < 1
            or not all(np.isfinite(v).all() for v in (a, b, x))):
        raise ValueError("Kiểm tra kích thước, giá trị hữu hạn và sai số.")
    if np.linalg.cond(a) >= 1/np.sqrt(np.finfo(float).eps):
        return None
    return bool(np.allclose(a @ x, b, rtol=tol, atol=tol)
                and np.allclose(np.linalg.solve(a, b), x, rtol=tol, atol=tol))
