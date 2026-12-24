# kakuro-solver

A Kakuro puzzle solver - built entirely from scratch - assigns
digits 1-9 to every white cell through backtracking, pruning the
moment a partial assignment can no longer possibly satisfy a run's
sum or distinctness constraint.

## Decisions worth knowing

- **What a run requires**: a maximal horizontal or vertical strip
  of white cells with a clue - its digits must all be distinct and
  sum exactly to the clue. Every cell belongs to exactly one
  horizontal and one vertical run simultaneously, so placing a
  digit commits to both at once.
- **Early pruning, not just a final check**: every digit placement
  immediately re-checks every run that cell belongs to - a repeated
  digit, or a running sum that already exceeds the clue, abandons
  the branch on the spot instead of filling in further first.
- **Cell visiting order doesn't affect correctness**: constraints
  are checked against whichever of a run's cells happen to be
  filled so far, not assuming a particular fill order within the
  run - the same valid assignment is found regardless of visiting
  order, which only changes how fast dead ends are discovered.

## Usage

```python
from kakuro_solver import solve

cells = [(0, 0), (0, 1), (1, 0)]
runs = [([(0, 0), (0, 1)], 4), ([(0, 0), (1, 0)], 3)]
solve(cells, runs)   # {(0, 0): 1, (0, 1): 3, (1, 0): 2}, or None
```

## Tests

`pytest` (5 tests, including a hand-verifiable `{1,2,3}` ground
truth and a tight shared-cell constraint) plus an end-to-end demo:
a fully interlocked 2x2 grid and a longer 5-cell run.

- `test_a_three_cell_run_summing_to_six_uses_exactly_one_two_three`
  is the strongest available correctness check against a known
  ground truth - the only way to pick 3 distinct digits from 1-9
  summing to 6 is `{1, 2, 3}`, with no other combination possible.

## Known limitations

- Pure backtracking with sum-overflow and distinctness pruning, no
  more advanced constraint propagation (such as precomputing which
  digit combinations are even possible for a given run length and
  sum) - sufficient for the puzzle sizes this project targets, but
  a much larger grid could benefit from that extra propagation.
- Does not validate that the given runs form a geometrically
  consistent Kakuro grid (overlapping runs, duplicate clues, or
  cells outside any run) - it assumes the caller supplies a
  well-formed puzzle.
