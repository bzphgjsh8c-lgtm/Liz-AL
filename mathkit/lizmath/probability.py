"""Exact finite probability tables, a second count, and a labelled estimate."""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
from typing import Iterable


def _prob(value) -> F:
    # Read the given decimal, not its floating-point binary expansion.
    p = F(str(value))
    if not 0 <= p <= 1:
        raise ValueError("Xác suất phải nằm trong [0, 1].")
    return p


def _distribution(values: Iterable) -> tuple[F, ...]:
    weights = tuple(map(_prob, values))
    if sum(weights) != 1:
        raise ValueError("Các xác suất phải có tổng bằng 1. Kiểm tra số liệu làm tròn.")
    return weights


@dataclass(frozen=True)
class Events:
    # Rows A, not A. Columns B, not B.
    table: tuple[tuple[F, F], tuple[F, F]]
    union: F
    a_given_b: F | None
    b_given_a: F | None
    independent: bool
    disjoint: bool


def event_pair(a, b, both) -> Events:
    """Validate P(A), P(B), P(A∩B) and infer both conditional directions."""
    a, b, both = map(_prob, (a, b, both))
    union = a + b - both
    if both > min(a, b) or union > 1:
        raise ValueError("Bảng xác suất có ô âm.")
    return Events(((both, a - both), (b - both, 1 - union)), union,
                  both / b if b else None, both / a if a else None,
                  both == a*b, both == 0)


@dataclass(frozen=True)
class Bayes:
    joint: tuple[F, ...]
    evidence: F
    posterior: tuple[F, ...]


def bayes(priors: Iterable, likelihoods: Iterable) -> Bayes:
    """Rows are positive-probability hypotheses H_i forming a partition."""
    p = _distribution(priors)
    if 0 in p:
        raise ValueError("Loại nhánh có xác suất 0 trước khi tính xác suất có điều kiện.")
    joint = tuple(a * _prob(b) for a, b in zip(p, likelihoods, strict=True))
    evidence = sum(joint)
    if not evidence:
        raise ValueError("Không thể điều kiện hóa trên biến cố có xác suất 0.")
    return Bayes(joint, evidence, tuple(x / evidence for x in joint))


def moments(values: Iterable, probabilities: Iterable) -> tuple[F, F]:
    """Return E[X], Var[X] for a finite distribution."""
    p = _distribution(probabilities)
    x = tuple(F(str(v)) for v in values)
    mean = sum(v*w for v, w in zip(x, p, strict=True))
    return mean, sum((v-mean)**2 * w for v, w in zip(x, p))


@dataclass(frozen=True)
class Estimate:
    estimate: float
    trials: int
    seed: int
    hits: int


@dataclass(frozen=True)
class Draw:
    """Probability of exactly k marked items in a uniform sample."""
    total: int
    marked: int
    draws: int
    k: int
    replace: bool = False

    def __post_init__(self):
        if any(type(n) is not int for n in (self.total, self.marked, self.draws, self.k)):
            raise ValueError("Số lượng phải là số nguyên.")
        if type(self.replace) is not bool or not (self.total > 0 and 0 <= self.marked <= self.total):
            raise ValueError("Kiểm tra tổng số phần tử, số được đánh dấu và cách rút.")
        if min(self.draws, self.k) < 0 or (not self.replace and self.draws > self.total):
            raise ValueError("Số lượt hoặc số phần tử cần đếm không hợp lệ.")

    def exact(self) -> F:
        n, m, r, k = self.total, self.marked, self.draws, self.k
        if k > r:
            return F(0)
        if self.replace:
            return F(comb(r, k) * m**k * (n-m)**(r-k), n**r)
        return F(comb(m, k)*comb(n-m, r-k), comb(n, r))

    def enumerate(self, limit: int = 100_000) -> F:
        """Count labelled outcomes with a limit on work and pool size."""
        n, r = self.total, self.draws
        if max(n, r, 1) > limit:
            raise ValueError("Vượt giới hạn liệt kê.")
        count = 1
        for i in range(r if self.replace else min(r, n-r)):
            count = count*n if self.replace else count*(n-i)//(i+1)
            if count * max(1, r) > limit:
                raise ValueError("Vượt giới hạn liệt kê.")
        pool = range(n)
        outcomes = product(pool, repeat=r) if self.replace else combinations(pool, r)
        hits = sum(sum(i < self.marked for i in sample) == self.k for sample in outcomes)
        return F(hits, count)

    def monte_carlo(self, *, trials: int = 10_000, seed: int = 18) -> Estimate:
        """Independent reproducible simulation. Never a proof."""
        import numpy as np
        if type(trials) is not int or not 1 <= trials <= 1_000_000:
            raise ValueError("Chọn từ 1 đến 1.000.000 phép thử.")
        if type(seed) is not int or seed < 0:
            raise ValueError("Cần hạt giống nguyên không âm.")
        rng = np.random.default_rng(seed)
        if self.replace:
            counts = rng.binomial(self.draws, self.marked/self.total, trials)
        else:
            counts = rng.hypergeometric(self.marked, self.total-self.marked, self.draws, trials)
        hits = int(np.count_nonzero(counts == self.k))
        return Estimate(hits / trials, trials, seed, hits)
