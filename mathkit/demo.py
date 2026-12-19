"""Two original school examples. Run with bash mathkit/run.sh demo.py."""
from pathlib import Path
import sympy as sp
from lizmath.geometry import draw_circumcircle
from lizmath.plots import rational_plot

folder = Path("../out/math")
folder.mkdir(exist_ok=True, parents=True)
draw_circumcircle(folder/"circumcircle.png")
x = sp.Symbol("x", real=True)
gaps = rational_plot((x-1)*(x+2), (x-1)*(x-2), x, -3, 5, folder/"function.png")
if gaps != [(1, "hole"), (2, "pole")]:
    raise ArithmeticError("Phân loại sai điểm gián đoạn.")
print(folder, gaps)
