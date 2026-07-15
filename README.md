# Engineering Take-Home: Sequence Analytics

Thanks for taking the time to work through this exercise. It's designed to take
roughly **2–3 hours**. We care much more about clear, correct, well-structured
code than about how many bonus tasks you finish.

## Background

`data/sequence.txt` contains a single line: a long stream of positive integers
separated by dots (`.`), e.g.

```
314.3132.946.1649.2801.2153.574.3008.122.2178. ...
```

Every value is in the range `1..3500`. There are several hundred thousand of
them, so please be mindful of memory and time complexity.

## Your task

Implement the functions stubbed out in `src/solution.py`. All of them operate on
the parsed sequence of integers.

1. **`parse_sequence(path)`** — read the file and return the integers in order.
2. **`summary(nums)`** — return count, min, max, mean, and median.
3. **`top_k_frequent(nums, k)`** — the `k` most frequently occurring values,
   most common first. Break ties by smaller value first.
4. **`max_window_sum(nums, w)`** — over every contiguous window of length `w`,
   return the `(start_index, sum)` of the window with the largest sum. If there
   are ties, return the earliest window.
5. **`longest_increasing_run(nums)`** — the length of the longest strictly
   increasing contiguous run.

### Bonus (optional)

6. **`count_pairs_summing_to(nums, target)`** — number of index pairs `(i, j)`
   with `i < j` and `nums[i] + nums[j] == target`. Aim for better than O(n²).

## Constraints & expectations

- Standard library only (no `numpy`/`pandas`); we want to see your algorithms.
- The dataset is large — a naive O(n·w) window scan or O(n²) pair count will be
  too slow. Reach for the right approach.
- Handle obvious edge cases (empty input, `w` larger than the sequence, etc.).
- Add tests. `tests/test_solution.py` has a couple to get you started.

## Running

```bash
python -m pytest            # run the tests
python -m src.solution      # prints a summary of the dataset (once implemented)
```

## What we evaluate

| Area | What we look for |
|------|------------------|
| Correctness | Functions return the right results on the dataset and edge cases |
| Complexity | Sensible time/space; no accidental quadratic blowups |
| Readability | Clear naming, small functions, useful comments where non-obvious |
| Testing | Meaningful tests, including edge cases |
| Communication | A short note on choices/trade-offs (see below) |

## Submitting

Fork or clone this repo, commit your work, and share a link (or a zip). Include
a short `NOTES.md` describing your approach, complexity of each function, and
anything you'd improve with more time.

Good luck — and please reach out if anything is ambiguous.
