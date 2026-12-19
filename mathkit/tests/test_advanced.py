from fractions import Fraction as F
from itertools import combinations

import pytest
import sympy as sp

from lizmath.advanced import (balance, check_squares, check_sum, logic_counterexample,
                              mixture, nonadjacent, remainders)

n, a, b, c = sp.symbols("n a b c", real=True)


@pytest.mark.reasoning
def test_odd_sum():
    assert check_sum(2*n-1, n**2, n).proved


@pytest.mark.reasoning
def test_cube_sum():
    assert check_sum(n**3, (n*(n+1)/2)**2, n, start=0).proved


@pytest.mark.detection
def test_wrong_constant_in_induction():
    check = check_sum(n, n*(n+1)/2+1, n)
    assert check.step_error == 0 and check.base_error == 1 and not check.proved


@pytest.mark.detection
def test_polynomial_matches_first_four_only():
    fake = n**2 + (n-1)*(n-2)*(n-3)*(n-4)
    check = check_sum(2*n-1, fake, n)
    assert not check.proved and check.base_error == 0 and check.step_error.subs(n, 4) == 24


@pytest.mark.detection
def test_nonpolynomial_outside_certificate():
    with pytest.raises(ValueError):
        check_sum(1/n, 1, n)


@pytest.mark.reasoning
def test_cauchy_three_terms_with_equality():
    gap = a**2 + b**2 + c**2 - (a+b+c)**2/3
    assert check_squares(gap, [(F(1, 3), x) for x in (a-b, b-c, c-a)], [a, b, c])
    assert gap.subs({b: a, c: a}) == 0


@pytest.mark.detection
def test_wrong_square_identity():
    assert not check_squares(a**2+b**2-2*a*b, [(1, a+b)], [a, b])


@pytest.mark.detection
def test_negative_weight():
    with pytest.raises(ValueError):
        check_squares(-a**2, [(-1, a)], [a])


@pytest.mark.detection
def test_inexact_certificate():
    with pytest.raises(ValueError):
        check_squares(0.5*a**2, [(F(1, 2), a)], [a])


@pytest.mark.reasoning
def test_three_consecutive_product():
    assert remainders(n**3-n, n, 6) == (0,)*6


@pytest.mark.reasoning
def test_no_square_sum_equals_three_mod_four():
    possible = remainders(n**2, n, 4)
    assert {(x+y) % 4 for x in possible for y in possible} == {0, 1, 2}


@pytest.mark.detection
def test_residue_argument_cannot_divide_by_two():
    with pytest.raises(ValueError):
        remainders(n*(n+1)/2, n, 2)


@pytest.mark.reasoning
def test_contrapositive():
    assert logic_counterexample(["p", "q"], lambda p, q: (not p or q) == (q or not p)) is None


@pytest.mark.detection
def test_converse_not_equivalent():
    bad = logic_counterexample(["p", "q"], lambda p, q: (not p or q) == (not q or p))
    assert bad == {"p": False, "q": True}


@pytest.mark.answer
def test_line_arrangements():
    assert nonadjacent(10, 4) == 35


@pytest.mark.answer
def test_cyclic_arrangements():
    assert nonadjacent(10, 4, circle=True) == 25


@pytest.mark.reasoning
def test_cyclic_count_independent_enumeration():
    cases = combinations(range(9), 3)
    valid = sum(all((i+1) % 9 not in group for i in group) for group in cases)
    assert valid == nonadjacent(9, 3, circle=True) == 30


@pytest.mark.answer
def test_maximum_on_odd_circle():
    assert nonadjacent(7, 4, circle=True) == 0


@pytest.mark.answer
def test_empty_choice():
    assert nonadjacent(0, 0) == 1


@pytest.mark.answer
def test_increasing_population():
    assert balance(10000, "0.02", 2) == 10404


@pytest.mark.answer
def test_half_life():
    assert balance(20, "-0.5", 3) == F(5, 2)


@pytest.mark.answer
def test_zero_interest():
    assert balance(500, 0, 12, 100) == 1700


@pytest.mark.reasoning
def test_calculate_end_of_period_by_recurrence():
    sequence = F(1000)
    for _ in range(6):
        sequence = sequence * F(101, 100) + 50
    assert balance(1000, F(1, 100), 6, 50) == sequence


@pytest.mark.answer
def test_deposits_start_of_period():
    assert balance(0, "0.1", 2, 100, due=True) == 231


@pytest.mark.detection
def test_negative_deposit():
    with pytest.raises(ValueError):
        balance(1000, ".1", 2, -100)


@pytest.mark.answer
def test_weighted_concentration():
    assert mixture([(200, ".15"), (300, ".05")]) == F(9, 100)


@pytest.mark.detection
def test_zero_mass():
    with pytest.raises(ValueError):
        mixture([(0, ".35")])


@pytest.mark.detection
def test_percent_as_fraction():
    with pytest.raises(ValueError):
        mixture([(200, 15)])
