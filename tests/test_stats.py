import pytest
from dev_toolkit.stats import mean, median, mode, variance, std_dev, percentile, describe, correlation


class TestMean:
    def test_basic(self): assert mean([1, 2, 3, 4, 5]) == 3.0
    def test_empty(self): assert mean([]) == 0
    def test_single(self): assert mean([7]) == 7.0

class TestMedian:
    def test_odd(self): assert median([1, 3, 5]) == 3
    def test_even(self): assert median([1, 2, 3, 4]) == 2.5

class TestMode:
    def test_basic(self): assert mode([1, 1, 2, 3]) == [1]
    def test_bimodal(self): assert mode([1, 1, 2, 2, 3]) == [1, 2]

class TestVariance:
    def test_population(self): assert abs(variance([2, 4, 4, 4, 5, 5, 7, 9]) - 4.0) < 0.01

class TestStdDev:
    def test_basic(self):
        data = [2, 4, 4, 4, 5, 5, 7, 9]
        assert abs(std_dev(data) - 2.0) < 0.01

class TestPercentile:
    def test_median(self): assert percentile([1, 2, 3, 4, 5], 50) == 3

class TestDescribe:
    def test_basic(self):
        d = describe([1, 2, 3, 4, 5])
        assert d["count"] == 5
        assert d["mean"] == 3.0

class TestCorrelation:
    def test_perfect(self): assert abs(correlation([1, 2, 3], [2, 4, 6]) - 1.0) < 0.01
    def test_no_correlation(self): assert abs(correlation([1, 2, 3], [3, 2, 1]) - (-1.0)) < 0.01
