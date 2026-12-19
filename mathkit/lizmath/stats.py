"""School statistics. Total count n in the denominator; exact rational inputs."""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import accumulate
from math import sqrt
from statistics import median
from typing import Iterable


@dataclass(frozen=True)
class Summary:
    n: int
    frequencies: tuple[int, ...]
    relative: tuple[F, ...]
    mean: F
    variance: F
    q1: F | None
    median: F
    q3: F | None
    span: F
    modes: tuple[F, ...]
    grouped: bool

    @property
    def iqr(self) -> F | None:
        if self.q1 is None or self.q3 is None:
            return None
        return self.q3 - self.q1

    @property
    def std_approx(self) -> float:
        return sqrt(self.variance)


def _summarize(values, counts, quartiles, span, modes, grouped):
    n = sum(counts)
    relative = tuple(F(c, n) for c in counts)
    mean = sum(x*f for x, f in zip(values, relative, strict=True))
    variance = sum(f*(x-mean)**2 for x, f in zip(values, relative))
    return Summary(n, counts, relative, mean, variance, *quartiles, span, modes, grouped)


def raw(values: Iterable) -> Summary:
    """Sorted frequencies. Exclude the middle observation for odd n."""
    data = sorted(F(str(x)) for x in values)
    n = len(data)
    if n == 0:
        raise ValueError("Mẫu rỗng.")
    freq = Counter(data)
    peak = max(freq.values())
    modes = tuple(x for x in freq if freq[x] == peak and peak > 1)
    q1 = median(data[:n//2]) if n > 1 else None
    q3 = median(data[(n+1)//2:]) if n > 1 else None
    return _summarize(freq.keys(), tuple(freq.values()), (q1, median(data), q3),
                      data[-1]-data[0], modes, False)


def grouped(edges: Iterable, frequencies: Iterable[int]) -> Summary:
    """Grouped estimates, linear interpolation within each class.

    Mode is interpolated only for a unique peak and equal widths. The two
    outermost bins must be populated, so the reported span is unambiguous.
    """
    limits = tuple(F(str(x)) for x in edges)
    counts = tuple(frequencies)
    if not counts or len(limits) != len(counts)+1:
        raise ValueError("Mỗi nhóm cần hai biên liên tiếp và một tần số.")
    widths = [b-a for a, b in zip(limits, limits[1:])]
    if min(widths) <= 0:
        raise ValueError("Biên nhóm phải tăng nghiêm ngặt.")
    if any(type(c) is not int or c < 0 for c in counts) or not counts[0] or not counts[-1]:
        raise ValueError("Dùng tần số nguyên không âm và bỏ nhóm rỗng ở hai đầu.")
    cumulative = tuple(accumulate(counts))
    n = cumulative[-1]

    def quantile(k):
        target = F(k*n, 4)
        i = next(j for j, end in enumerate(cumulative) if end >= target)
        previous = cumulative[i] - counts[i]
        return limits[i] + widths[i]*(target-previous)/counts[i]

    modes = ()
    peak = max(counts)
    if len(set(widths)) == 1 and counts.count(peak) == 1 and len(counts) > 1:
        i = counts.index(peak)
        left = peak - (counts[i-1] if i else 0)
        right = peak - (counts[i+1] if i+1 < len(counts) else 0)
        modes = (limits[i] + widths[i]*left/(left+right),)
    mids = tuple(x + w/2 for x, w in zip(limits, widths))
    return _summarize(mids, counts, tuple(map(quantile, (1, 2, 3))),
                      limits[-1]-limits[0], modes, True)
