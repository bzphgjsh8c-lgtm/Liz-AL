from fractions import Fraction as F

import pytest

from lizmath.stats import grouped, raw


@pytest.mark.answer
def test_school_quartiles_exclude_odd_middle():
    data = raw([2, 1, 30, 3, 5, 2, 3])
    assert (data.q1, data.median, data.q3, data.iqr) == (2, 3, 5, 3)
    assert data.modes == (2, 3)
    assert data.span == 29


@pytest.mark.answer
def test_even_sample():
    data = raw([1, 2, 5, 6])
    assert (data.q1, data.median, data.q3) == (F(3, 2), F(7, 2), F(11, 2))
    assert data.modes == ()


@pytest.mark.answer
def test_single_value():
    data = raw([5])
    assert data.mean == data.median == 5
    assert data.variance == 0
    assert data.iqr is None


@pytest.mark.reasoning
def test_school_divisor_and_translation():
    import numpy as np
    sample = [3, 4, 4, 6, 7]
    data = raw(sample)
    assert data.mean == F(24, 5)
    assert data.variance == F(sum(i*i for i in sample), 5) - data.mean**2
    assert data.variance == raw([i+100 for i in sample]).variance
    assert data.std_approx == pytest.approx(np.std(sample, ddof=0))


@pytest.mark.answer
def test_grouped_estimates():
    data = grouped([0, 10, 20, 30], [2, 5, 3])
    assert data.grouped and data.mean == 16 and data.variance == 49
    assert (data.q1, data.median, data.q3) == (11, 16, F(65, 3))
    assert data.modes == (16,)
    assert data.relative == (F(1, 5), F(1, 2), F(3, 10))
    assert data.span == 30


@pytest.mark.answer
def test_grouped_quartile_boundary():
    data = grouped([0, 10, 20, 30], [2, 4, 2])
    assert (data.q1, data.median, data.q3) == (10, 15, 20)


@pytest.mark.answer
def test_grouped_zero_inside():
    data = grouped([0, 10, 20, 30], [3, 0, 3])
    assert data.median == 10  # first cumulative count >= n/2
    assert data.modes == ()


@pytest.mark.detection
def test_unequal_widths_do_not_guess_mode():
    assert grouped([0, 5, 20], [3, 5]).modes == ()


@pytest.mark.detection
@pytest.mark.parametrize("edges,counts", [
    ([1, 2, 3], [1]), ([1, 2, 2], [1, 1]), ([1, 5], [0]),
    ([1, 2, 3], [1, -1]), ([1, 2, 3], [1, 1.5]),
])
def test_missing_or_invalid_classes(edges, counts):
    with pytest.raises(ValueError):
        grouped(edges, counts)


@pytest.mark.detection
def test_empty_sample():
    with pytest.raises(ValueError):
        raw([])
