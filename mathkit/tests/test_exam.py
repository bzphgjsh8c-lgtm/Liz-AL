from decimal import Decimal
from fractions import Fraction

import pytest

from lizmath.exam import check_order, check_short, check_true_false, mcq_answer, require_data, rounded


@pytest.mark.answer
def test_mcq_domain_rejects_cancelled_root():
    # (x²-4)/(x-2)=5 has solution x=3. Clearing the denominator also produces x=2.
    options = {"A": 2, "B": -2, "C": 4, "D": 3}
    matches = {key: x != 2 and Fraction(x*x-4, x-2) == 5 for key, x in options.items()}
    assert mcq_answer(matches) == "D"


@pytest.mark.answer
def test_mcq_negative_wording():
    # Which number does NOT satisfy |2x-1| <= 3?
    assert mcq_answer({k: abs(2*x - 1) > 3 for k, x in zip("ABC", [-1, 0, 3])}) == "C"


@pytest.mark.answer
def test_true_false_each_statement():
    # For x=-3, check x²=9, x>0, x³=-9 and x+3=0.
    x = -3
    truths = {"a": x*x == 9, "b": x > 0, "c": x**3 == -9, "d": x+3 == 0}
    assert check_true_false(truths, {"a": True, "b": False, "c": True, "d": False}) == {
        "a": True, "b": True, "c": False, "d": False,
    }


@pytest.mark.answer
def test_short_distance_answer():
    assert check_short(Fraction(25, 8), "3,13", places=2, unit="km", submitted_unit="km")


@pytest.mark.answer
def test_exact_short_without_rounding():
    assert check_short(Fraction(9, 40), "0.225")


@pytest.mark.answer
def test_round_negative_midpoint():
    assert rounded(Decimal("-3.145"), 2) == Decimal("-3.15")


@pytest.mark.reasoning
def test_round_once_below_midpoint():
    # Round 1.2449 straight to hundredths. Rounding via 1.245 changes the result.
    x = Fraction(12449, 10000)
    assert x < Fraction(249, 200)
    assert rounded(x, 2) == Decimal("1.24") != rounded(rounded(x, 3), 2)


@pytest.mark.system
def test_question_numbers_restart_with_section():
    check_order(["I.1", "I.2", "II.1"], ["I.1", "I.2", "II.1"])
    require_data({"x": 0, "b": False}, "x", "b")


@pytest.mark.detection
@pytest.mark.parametrize("data", [{}, {"a": None}, {"a": " "}])
def test_missing_coefficient(data):
    with pytest.raises(ValueError, match="dữ kiện"):
        require_data(data, "a")


@pytest.mark.detection
@pytest.mark.parametrize("seen", [["I.1"], ["I.2", "I.1"], ["I.1", "I.1"], ["I.1", "I.2", "I.3"], {"I.1", "I.2"}])
def test_order_error(seen):
    with pytest.raises(ValueError):
        check_order(["I.1", "I.2"], seen)


@pytest.mark.detection
@pytest.mark.parametrize("choices", [
    {"A": False, "B": False}, {"A": True, "B": True},
    {"A": True, "B": None}, {"A": True},
])
def test_mcq_no_confident_unique_choice(choices):
    with pytest.raises(ValueError):
        mcq_answer(choices)


@pytest.mark.detection
def test_omitted_false_statement_does_not_default_to_false():
    with pytest.raises(ValueError):
        check_true_false({"a": True, "b": False}, {"a": True})


@pytest.mark.detection
def test_reject_wrong_unit():
    assert not check_short(50, 50, unit="m", submitted_unit="cm")


@pytest.mark.detection
def test_student_answer_not_rounded_again():
    assert not check_short(Fraction(2, 3), "0,666", places=2)


@pytest.mark.detection
@pytest.mark.parametrize("bad", ["", "nan", "3+4", "1.2,3", "3 km", "2e8"])
def test_invalid_numeric_answer(bad):
    with pytest.raises(ValueError):
        check_short(3, bad)


@pytest.mark.detection
def test_reject_implicit_binary_float():
    with pytest.raises(TypeError):
        rounded(2.675, 2)
