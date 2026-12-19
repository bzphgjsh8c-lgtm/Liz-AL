import pytest
import sympy as s
from lizmath.guide import plan, practice
from lizmath.numeric import check_linear, refine
from lizmath.plots import rational_plot


@pytest.mark.system
def test_route_by_grade():
    assert "đạo hàm" not in plan("optimization", 9).method
    assert "đạo hàm" in plan("optimization", 12).method


@pytest.mark.system
@pytest.mark.parametrize("mode", ["short", "mcq", "tf"])
def test_exam_mode(mode):
    assert plan("geometry", 11, mode).presentation != plan("geometry", 11).presentation


@pytest.mark.detection
def test_missing_info():
    with pytest.raises(ValueError, match="bán kính"):
        plan("geometry", 10, missing=["bán kính"])


@pytest.mark.answer
@pytest.mark.parametrize("level", [1, 2, 3])
def test_practice_equation(level):
    assert practice("equation", level)[2] == ["x = 2", "x = 3", "x = 4"][level-1]


@pytest.mark.answer
@pytest.mark.parametrize("level", [1, 2, 3])
def test_practice_draws(level):
    assert practice("probability", level)[2] == ["3/5", "18/35", "3/7"][level-1]


@pytest.mark.answer
def test_garden():
    assert practice("optimization", 3)[2] == "1800 m², khi x = 30 m"


@pytest.mark.answer
def test_linear():
    assert check_linear([[2, 1], [1, -1]], [5, 1], [2, 1])


@pytest.mark.detection
def test_singular_does_not_confirm_uniqueness():
    assert check_linear([[1, 1], [2, 2]], [3, 6], [1, 2]) is None


@pytest.mark.answer
def test_precision():
    approx = refine(lambda m: m.quad(lambda x: 4/(1+x*x), [0, 1]), 20)
    assert approx.stable and approx.decimal == "3.1415926535897932385"


@pytest.mark.detection
def test_cancellation():
    assert not refine(lambda m: (m.mpf("1e50") + 1) - m.mpf("1e50"), 20).stable


@pytest.mark.reasoning
def test_distinguish_hole_and_pole(tmp_path):
    x = s.Symbol('x', real=True)
    assert rational_plot((x-1)*(x+2), (x-1)*(x-2), x, -3, 4,
                         tmp_path/"curve.png") == [(1, "hole"), (2, "pole")]


@pytest.mark.detection
@pytest.mark.parametrize("position", range(3))
def test_real_system_does_not_drop_imaginary_parts(position):
    import numpy as np
    values = [[[1]], [2], [2]]
    values[position] = np.array(values[position]) + 100j
    with pytest.raises(ValueError, match="thực"):
        check_linear(*values)


@pytest.mark.detection
def test_low_precision_input():
    import numpy as np
    with pytest.raises(ValueError):
        refine(lambda _: np.float32(1/3))


@pytest.mark.detection
def test_real_primitive_has_no_imaginary_constant():
    from lizmath.calculus import primitive_check
    x = s.Symbol("x", real=True)
    assert primitive_check(1, x+s.I, x, 1, 2) is None


@pytest.mark.answer
@pytest.mark.parametrize("level,answer", [(1, "100, khi x = 10"), (2, "400 m², khi x = 20 m")])
def test_quadratic_training(level, answer):
    assert practice("optimization", level)[2] == answer
