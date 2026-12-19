from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial, perm

import pytest

from lizmath.probability import Draw, bayes, event_pair, moments


@pytest.mark.answer
def test_conditional_table():
    info = event_pair("3/5", "1/2", "1/4")
    assert info.a_given_b == F(1, 2)
    assert info.b_given_a == F(5, 12)
    assert info.union == F(17, 20)
    assert info.table[1][1] == F(3, 20)


@pytest.mark.answer
def test_total_probability_and_bayes():
    result = bayes(["3/5", "2/5"], ["1/10", "1/4"])
    assert result.joint == (F(3, 50), F(1, 10))
    assert result.evidence == F(4, 25)
    assert result.posterior == (F(3, 8), F(5, 8))


@pytest.mark.reasoning
def test_bayes_base_rate_by_counting():
    # 200 students. Two groups contain 50 and 150. Each has 15 runners.
    result = bayes([F(50, 200), F(150, 200)], [.3, .1])
    assert result.posterior[0] == F(15, 15+15)
    assert sum(result.posterior) == 1


@pytest.mark.reasoning
def test_independence_vs_disjoint_events():
    coins = event_pair(.5, .5, .25)
    assert coins.independent and not coins.disjoint
    suit = event_pair(.25, .25, 0)
    assert suit.disjoint and not suit.independent


@pytest.mark.detection
def test_condition_on_null_event_is_undefined():
    assert event_pair(.25, 0, 0).a_given_b is None


@pytest.mark.detection
@pytest.mark.parametrize("p,likelihood", [
    ([1, 0], [1, 0]), ([.5, .5], [0, 0]), ([.9, .2], [1, 1]), ([1], []),
    ([1], [1.1]),
])
def test_invalid_probability_trees(p, likelihood):
    with pytest.raises(ValueError):
        bayes(p, likelihood)


@pytest.mark.detection
@pytest.mark.parametrize("values", [(.85, .75, .35), (.2, .8, .3)])
def test_inconsistent_joint(values):
    with pytest.raises(ValueError):
        event_pair(*values)


@pytest.mark.answer
@pytest.mark.parametrize("draw,expected", [
    (Draw(5, 2, 2, 1), F(3, 5)), (Draw(5, 2, 2, 1, True), F(12, 25)),
    (Draw(5, 2, 3, 3), 0), (Draw(5, 2, 5, 2), 1),
    (Draw(3, 1, 0, 0, True), 1), (Draw(1, 0, 2, 1, True), 0),
])
def test_sample(draw, expected):
    assert draw.exact() == expected == draw.enumerate()


@pytest.mark.reasoning
def test_paths_independent_of_order():
    from scipy.stats import hypergeom
    draw = Draw(12, 4, 5, 2)
    expected = hypergeom.pmf(2, 12, 4, 5)
    assert draw.exact() == draw.enumerate()
    assert float(draw.exact()) == pytest.approx(expected)


@pytest.mark.reasoning
def test_monte_carlo_is_estimate():
    draw = Draw(8, 3, 3, 1)
    result = draw.monte_carlo(trials=30_000, seed=120)
    assert result.hits / result.trials == result.estimate
    assert result == draw.monte_carlo(trials=30_000, seed=120)
    assert abs(result.estimate - draw.exact()) < .02


@pytest.mark.answer
def test_expectation_of_indicator_sum():
    # Number of heads in three fair coin tosses.
    p = [Draw(2, 1, 3, i, True).exact() for i in range(4)]
    assert moments(range(4), p) == (F(3, 2), F(3, 4))


@pytest.mark.reasoning
def test_newton_by_subset_products():
    # Coefficient of x^3 in (2x+1)^5.
    coefficient = sum(2**sum(p) for p in product([0, 1], repeat=5) if sum(p) == 3)
    assert coefficient == comb(5, 3) * 8 == 80


@pytest.mark.reasoning
def test_arrangements_of_four_from_six():
    pool = range(6)
    ordered = len(list(permutations(pool, 4)))
    unordered = len(list(combinations(pool, 4)))
    assert ordered == perm(6, 4) == unordered * factorial(4)


@pytest.mark.detection
def test_sampling_too_many():
    with pytest.raises(ValueError):
        Draw(4, 2, 5, 3)


@pytest.mark.detection
def test_enumeration_cap():
    with pytest.raises(ValueError, match="giới hạn"):
        Draw(100, 20, 50, 1).enumerate()
