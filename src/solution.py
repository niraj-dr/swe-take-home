"""Sequence analytics take-home.

Implement the functions below. See README.md for the full brief.

The input file (``data/sequence.txt``) is a single line of dot-separated
positive integers, each in the range 1..3500, e.g. "314.3132.946.1649".
"""

from __future__ import annotations

import os
from typing import List, Tuple

DEFAULT_DATA_PATH = os.path.join(
    os.path.dirname(os.path.dirname(__file__)), "data", "sequence.txt"
)


def parse_sequence(path: str = DEFAULT_DATA_PATH) -> List[int]:
    """Read ``path`` and return the integers in order.

    TODO: implement. Consider memory: the file has many values on one line.
    """
    raise NotImplementedError


def summary(nums: List[int]) -> dict:
    """Return {count, min, max, mean, median} for ``nums``.

    TODO: implement. Decide how you compute the median efficiently.
    """
    raise NotImplementedError


def top_k_frequent(nums: List[int], k: int) -> List[int]:
    """Return the ``k`` most frequent values, most common first.

    Ties broken by smaller value first.
    TODO: implement.
    """
    raise NotImplementedError


def max_window_sum(nums: List[int], w: int) -> Tuple[int, int]:
    """Return (start_index, sum) of the length-``w`` window with the largest sum.

    Earliest window wins ties.
    TODO: implement — avoid recomputing each window from scratch.
    """
    raise NotImplementedError


def longest_increasing_run(nums: List[int]) -> int:
    """Return the length of the longest strictly increasing contiguous run.

    TODO: implement.
    """
    raise NotImplementedError


def count_pairs_summing_to(nums: List[int], target: int) -> int:
    """Bonus: count index pairs (i < j) with nums[i] + nums[j] == target.

    Aim for better than O(n^2).
    TODO: implement (optional).
    """
    raise NotImplementedError


def main() -> None:
    nums = parse_sequence()
    print(summary(nums))


if __name__ == "__main__":
    main()
