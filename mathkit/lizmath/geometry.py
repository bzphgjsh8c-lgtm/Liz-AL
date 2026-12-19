"""Exact coordinates in Oxy/Oxyz. Only the diagram converts to floating point."""
from fractions import Fraction
from pathlib import Path

import sympy as sp


def _real(x):
    if isinstance(x, bool) or not isinstance(x, (int, Fraction, sp.Expr)):
        raise ValueError("Dùng tọa độ chính xác, ví dụ Rational(1, 2) thay cho 0.5.")
    x = sp.sympify(x, strict=True)
    if (x.is_number is not True or x.is_real is not True or
            x.is_finite is not True or x.has(sp.Float)):
        raise ValueError("Cần một số thực hữu hạn chính xác, không chứa tham số.")
    return x


def _vec(values, dim=None):
    if not isinstance(values, (tuple, list, sp.MatrixBase)) or len(values) not in (2, 3):
        raise ValueError("Cần hai hoặc ba tọa độ.")
    if dim is not None and len(values) != dim:
        raise ValueError("Số chiều tọa độ không khớp.")
    return sp.Matrix([_real(x) for x in values])


def _nonzero(value, msg):
    value = sp.simplify(value)
    if value.is_zero is not False:
        raise ValueError(msg)
    return value


def _pair(a, b):
    a = _vec(a)
    return a, _vec(b, len(a))


def _norm2(v):
    return _nonzero(v.dot(v), "Vectơ chỉ phương hoặc pháp tuyến phải khác 0.")


def _edges(a, b, c):
    a, b = _pair(a, b)
    u, v = b-a, _vec(c, len(a))-a
    gram = _nonzero(u.dot(u)*v.dot(v)-u.dot(v)**2, "Cần ba điểm không thẳng hàng.")
    return a, u, v, gram


def _coords(v):
    return tuple(map(sp.simplify, v))


def dot(u, v):
    u, v = _pair(u, v)
    return sp.simplify(u.dot(v))


def cross(u, v):
    return _coords(_vec(u, 3).cross(_vec(v, 3)))


def distance(a, b):
    a, b = _pair(a, b)
    return sp.sqrt(sp.simplify((a-b).dot(a-b)))


def angle(u, v, *, unoriented=False):
    """Radians. For lines or planes, unoriented=True selects the smaller angle."""
    u, v = _pair(u, v)
    cosine = sp.simplify(u.dot(v)/sp.sqrt(_norm2(u)*_norm2(v)))
    return sp.acos(abs(cosine) if unoriented else cosine)


def line_plane_angle(direction, normal):
    return sp.simplify(sp.pi/2-angle(_vec(direction, 3), _vec(normal, 3), unoriented=True))


def project_line(p, a, b):
    """Projection on the infinite line AB, not necessarily inside segment AB."""
    a, b = _pair(a, b)
    u = b-a
    return _coords(a + u*((_vec(p, len(a))-a).dot(u)/_norm2(u)))


def equation(a, b, c=None):
    """Return (n, d) in n·X + d = 0, through two points in 2D or three in 3D."""
    if c is None:
        a, b = _vec(a, 2), _vec(b, 2)
        normal = sp.Matrix([a[1]-b[1], b[0]-a[0]])
        _norm2(normal)
    else:
        a, u, v, _ = _edges(_vec(a, 3), b, c)
        normal = u.cross(v)
    return _coords(normal), sp.simplify(-normal.dot(a))


def project(p, normal, d, *, reflect=False):
    """Foot or reflection of p on the line/plane normal·X + d = 0."""
    p, n = _pair(p, normal)
    t = (p.dot(n) + _real(d))/_norm2(n)
    return _coords(p - (2 if reflect else 1)*t*n)


def line_distance(a, u, b, v):
    """Shortest distance between two infinite 3D lines with directions u and v."""
    u, v = _vec(u, 3), _vec(v, 3)
    delta = _vec(b, 3) - _vec(a, 3)
    _norm2(u)
    _norm2(v)
    n = u.cross(v)
    if sp.simplify(n.dot(n)).is_zero:
        return sp.simplify(delta.cross(u).norm()/u.norm())
    return sp.simplify(abs(delta.dot(n))/sp.sqrt(_norm2(n)))


def area(a, b, c):
    return sp.sqrt(_edges(a, b, c)[3])/2


def volume(a, b, c, d):
    """Volume of a nondegenerate tetrahedron."""
    a, u, v, _ = _edges(_vec(a, 3), b, c)
    det = _nonzero(u.cross(v).dot(_vec(d, 3)-a), "Bốn điểm đồng phẳng.")
    return abs(det)/6


def circumsphere(*points):
    """Circumcircle in Oxy or circumsphere in Oxyz. Return (center, radius²)."""
    if len(points) not in (3, 4):
        raise ValueError("Cần ba điểm phẳng hoặc bốn điểm không gian.")
    n = len(points)-1
    a = _vec(points[0], n)
    edges = [_vec(p, n)-a for p in points[1:]]
    matrix = sp.Matrix.vstack(*(e.T for e in edges))
    _nonzero(matrix.det(), "Điểm suy biến, không xác định duy nhất tâm.")
    offset = matrix.inv() * sp.Matrix([e.dot(e)/2 for e in edges])
    return _coords(a + offset), sp.simplify(offset.dot(offset))


def conic_residual(p, kind, a, b=None):
    """Residual for canonical, unrotated conics at the origin; zero means on curve."""
    x, y = _vec(p, 2)
    a = _real(a)
    if a.is_positive is not True:
        raise ValueError("Tham số a phải dương.")
    if kind == "parabola" and b is None:
        return sp.simplify(y**2 - 2*a*x)
    if kind in ("ellipse", "hyperbola") and b is not None:
        b = _real(b)
        if b.is_positive is not True or (kind == "ellipse" and (a-b).is_positive is not True):
            raise ValueError("Cần b > 0 và a > b khi xét elip trục lớn Ox.")
        sign = 1 if kind == "ellipse" else -1
        return sp.simplify((x/a)**2 + sign*(y/b)**2 - 1)
    raise ValueError("Cần ellipse(a,b), hyperbola(a,b) hoặc parabola(a).")


def draw_circumcircle(path):
    """Draw a worked construction to PNG using the exact solver above."""
    import numpy as np
    from matplotlib.backends.backend_agg import FigureCanvasAgg
    from matplotlib.figure import Figure
    from matplotlib.patches import Circle, Polygon

    a, b, c = (0, 0), (6, 0), (2, 4)
    center, r2 = circumsphere(a, b, c)
    ox, oy = map(float, center)
    h, k = project_line(center, a, b), project_line(center, a, c)
    ink, teal, coral = "#112D46", "#007872", "#BB4728"
    fig = Figure(figsize=(12, 6.7), facecolor="#F7F8F4", dpi=140)
    canvas = FigureCanvasAgg(fig)
    ax = fig.add_axes([.042, .104, .445, .80], aspect="equal", frameon=False)
    ax.set(xlim=(-1.1, 7.1), ylim=(-2.7, 4.9))
    ax.set_xticks(range(8))
    ax.set_yticks(range(-2, 5))
    ax.tick_params(length=0, labelsize=9, colors="#506876")
    ax.set_axisbelow(True)
    ax.grid(color="#DDE6E4", linewidth=.8)
    ax.axvline(0, color="#91A5AA")
    ax.axhline(0, color="#91A5AA")
    ax.add_patch(Circle((ox, oy), float(sp.sqrt(r2)), fill=False, lw=2.2, ec=teal))
    ax.add_patch(Polygon([a, b, c], fc="#D9EEE9", ec=ink, lw=2))
    ax.axvline(ox, color=coral, ls="--", lw=1.5, zorder=3)
    x = np.array(ax.get_xlim())
    ax.plot(x, (5-x)/2, c=coral, ls="--", lw=1.5, zorder=3)
    ax.plot([ox, b[0]], [oy, b[1]], c=teal, lw=1.6)
    for mid, end in [(h, b), (k, c)]:
        pos = np.array(mid, dtype=float)
        u = np.array(end)-pos
        v = np.array([ox, oy])-pos
        u *= .20/np.linalg.norm(u)
        v *= .20/np.linalg.norm(v)
        ax.plot(*(np.array([pos+u, pos+u+v, pos+v]).T), color=ink, lw=1.2)
    for p, label, offset in [(a, "A", (-18,-15)), (b, "B", (8,-14)), (c, "C", (-14,9)),
                             (center, "O", (8,7)), (h, "H", (7,-16)), (k, "K", (-18,-11))]:
        color = coral if label in "OHK" else ink
        ax.scatter(*p, s=42, c=color, edgecolors="white", zorder=4)
        ax.annotate(label, p, xytext=offset, textcoords="offset points",
                    fontsize=13, weight="bold", color=color, zorder=5)

    def note(y, text, size, color=ink, weight="normal"):
        fig.text(.525, y, text, fontsize=size, color=color, weight=weight)

    note(.865, "LIZ-AL     /     HÌNH HỌC OXY", 11, teal, "bold")
    note(.758, "Tìm tâm đường tròn ngoại tiếp", 18, weight="bold")
    note(.682, "Cho A(0, 0), B(6, 0) và C(2, 4).", 13)
    note(.562, "01    Dựng hai đường trung trực", 13, coral, "bold")
    note(.49, "Qua H(3, 0) vuông góc AB nên x = 3.", 12)
    note(.432, "Qua K(1, 2) vuông góc AC nên x + 2y = 5.", 12)
    note(.322, "02    Lấy giao điểm và kiểm tra", 13, coral, "bold")
    note(.25, "Giao điểm O(3, 1) cách đều ba đỉnh.", 12)
    note(.18, "OA² = OB² = OC² = 10", 12)
    note(.088, "(x − 3)² + (y − 1)² = 10", 18, teal, "bold")
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    canvas.print_png(target)
    return target
