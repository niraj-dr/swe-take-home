"""Starter tests. Add your own — especially edge cases.

These use small, hand-checkable inputs. They will fail until the corresponding
functions in src/solution.py are implemented.
"""

import os
import tempfile

import pytest

from src import solution


SAMPLE = [3, 1, 2, 2, 5, 4, 4, 4, 1]


def test_parse_sequence(tmp_path):
    p = tmp_path / "seq.txt"
    p.write_text("314.3132.946.1649.2801", encoding="ascii")
    assert solution.parse_sequence(str(p)) == [314, 3132, 946, 1649, 2801]


def test_summary_basic():
    s = solution.summary([1, 2, 3, 4])
    assert s["count"] == 4
    assert s["min"] == 1
    assert s["max"] == 4
    assert s["mean"] == pytest.approx(2.5)
    assert s["median"] == pytest.approx(2.5)


def test_top_k_frequent_tiebreak():
    # 4 appears 3x, then 1 and 2 appear 2x each -> smaller value first
    assert solution.top_k_frequent(SAMPLE, 2) == [4, 1]


def test_max_window_sum():
    # windows of size 3 over SAMPLE; the [5,4,4] window (index 4) sums to 13
    assert solution.max_window_sum(SAMPLE, 3) == (4, 13)


def test_longest_increasing_run():
    # SAMPLE = 3,1,2,2,5,4,4,4,1
    # strictly increasing contiguous runs: [3], [1,2], [2,5], [4], [4], [4,1?]
    # longest is length 2 (e.g. 1->2 or 2->5)
    assert solution.longest_increasing_run(SAMPLE) == 2


@pytest.mark.parametrize("target,expected", [(6, 2), (2, 0)])
def test_count_pairs(target, expected):
    # nums = [1,2,3,4,2]; pairs summing to 6: (2+4) and (4+2) -> 2 pairs
    nums = [1, 2, 3, 4, 2]
    assert solution.count_pairs_summing_to(nums, target) == expected
