import math
from typing import List, Optional, Tuple


def mean(values: List[float]) -> float:
    return sum(values) / len(values) if values else 0


def median(values: List[float]) -> float:
    s = sorted(values)
    n = len(s)
    if n == 0:
        return 0
    if n % 2 == 1:
        return s[n // 2]
    return (s[n // 2 - 1] + s[n // 2]) / 2


def mode(values: List[float]) -> List[float]:
    from collections import Counter
    counts = Counter(values)
    max_count = max(counts.values()) if counts else 0
    return sorted([v for v, c in counts.items() if c == max_count])


def variance(values: List[float], population: bool = True) -> float:
    m = mean(values)
    n = len(values) if population else len(values) - 1
    return sum((x - m) ** 2 for x in values) / n if n > 0 else 0


def std_dev(values: List[float], population: bool = True) -> float:
    return math.sqrt(variance(values, population))


def percentile(values: List[float], p: float) -> float:
    s = sorted(values)
    k = (len(s) - 1) * (p / 100)
    f = math.floor(k)
    c = math.ceil(k)
    if f == c:
        return s[int(k)]
    return s[f] * (c - k) + s[c] * (k - f)


def describe(values: List[float]) -> dict:
    return {
        "count": len(values),
        "mean": mean(values),
        "median": median(values),
        "std": std_dev(values),
        "min": min(values) if values else 0,
        "max": max(values) if values else 0,
        "p25": percentile(values, 25) if values else 0,
        "p75": percentile(values, 75) if values else 0,
    }


def correlation(x: List[float], y: List[float]) -> float:
    n = len(x)
    if n != len(y) or n < 2:
        return 0
    mx, my = mean(x), mean(y)
    cov = sum((xi - mx) * (yi - my) for xi, yi in zip(x, y)) / n
    sx, sy = std_dev(x), std_dev(y)
    return cov / (sx * sy) if sx * sy != 0 else 0


def linear_regression(x: List[float], y: List[float]) -> Tuple[float, float]:
    n = len(x)
    mx, my = mean(x), mean(y)
    slope = sum((xi - mx) * (yi - my) for xi, yi in zip(x, y)) / sum((xi - mx) ** 2 for xi in x) if x else 0
    intercept = my - slope * mx
    return slope, intercept
