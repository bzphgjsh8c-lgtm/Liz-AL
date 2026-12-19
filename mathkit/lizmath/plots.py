"""Plot a real rational function without linking the two sides of a pole."""
from pathlib import Path

import numpy as np
import sympy as sp
from matplotlib.figure import Figure

from .algebra import polynomial
from .calculus import interval


def rational_plot(numerator, denominator, x, lo, hi, path, *, ylim=(-10, 10)):
    """Pass original numerator and denominator separately, before cancellation."""
    region = interval(lo, hi)
    p, q = polynomial(numerator, x), polynomial(denominator, x)
    if q.is_zero:
        raise ValueError("Mẫu đồng nhất bằng 0.")
    roots = sorted(set(r for r in q.real_roots() if r in region))
    cuts = sorted(set([region.start, region.end] + roots))
    q0 = q.exquo(p.gcd(q))  # stripped factors only used for classifying gaps
    fig = Figure(figsize=(9.6, 5.4), layout="constrained", facecolor="#f8f7f2")
    ax = fig.subplots()
    ax.set(facecolor="#f8f7f2", xlim=(float(lo), float(hi)), ylim=ylim, xlabel="x", ylabel="y")
    ax.set_title("Đồ thị hàm số   $y=" + rf"\frac{{{sp.latex(p.as_expr())}}}{{{sp.latex(q.as_expr())}}}" + "$",
                 loc="left", color="#19324d", pad=14, fontsize=17)
    ax.grid(color="#dddeda", linewidth=.65)
    ax.axhline(0, color="#58637c", lw=.9)
    ax.axvline(0, color="#58637c", lw=.9)

    def values(poly, xs):
        return np.polyval([float(a) for a in poly.all_coeffs()], xs)

    for a, b in zip(cuts, cuts[1:]):
        xs = np.linspace(float(a), float(b), 801)
        xs = xs[1 if a in roots else 0:-1 if b in roots else None]
        with np.errstate(divide="ignore", invalid="ignore"):
            ys = values(p, xs)/values(q, xs)
        ax.plot(xs, ys, lw=2.5, color="#007c82")
    flags = []
    for root in roots:
        if q0.eval(root).equals(0):
            ax.axvline(float(root), ls="--", color="#ca552c", label="Tiệm cận đứng" if "pole" not in flags else None)
            flags.append("pole")
        else:
            height = sp.limit(p.as_expr()/q.as_expr(), x, root)
            ax.scatter([float(root)], [float(height)], facecolor="white", edgecolor="#ca552c",
                       linewidth=2, s=72, zorder=5, label="Điểm loại" if "hole" not in flags else None)
            flags.append("hole")
    if flags:
        ax.legend(frameon=False, loc="upper left")
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(target, dpi=160)
    return list(zip(roots, flags))
