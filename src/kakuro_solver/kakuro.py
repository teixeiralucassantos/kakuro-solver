"""A Kakuro puzzle solver - built from scratch - assigns digits
1-9 to every white cell through backtracking, pruning the moment a
partial assignment can no longer possibly satisfy a run's sum or
distinctness constraint.

## What a run requires

A "run" is a maximal horizontal or vertical strip of white cells
with a clue number: the digits filling it must all be distinct (no
repeats within that one run) and must sum to the clue. Every white
cell belongs to exactly one horizontal run and one vertical run
simultaneously, so placing a digit in a cell is really making two
commitments at once.

## Why early pruning matters here

Checking a run's sum and distinctness only once it's completely
filled would mean exploring huge numbers of combinations that were
already doomed partway through. Instead, every time a digit is
placed, every run that cell belongs to is re-checked immediately:
if the digit repeats one already in that run, or if the running sum
already exceeds the clue (impossible to recover from, since every
remaining digit can only add more), the branch is abandoned on the
spot rather than being filled in further first.

## Why cell order doesn't affect correctness

Backtracking tries digits for cells in a fixed order, but since
every run's constraints are checked against whichever of its cells
happen to be filled so far (not assuming a particular order within
the run), the search finds the same valid assignment regardless of
what order the cells are visited in - the order only affects how
quickly dead ends are discovered, not whether a solution exists.
"""

from __future__ import annotations

from collections import defaultdict

__all__ = ["solve"]


def solve(cells, runs):
    """`cells` is an iterable of white-cell `(row, col)` positions.
    `runs` is a list of `(run_cells, target_sum)`, where
    `run_cells` is the list of `(row, col)` positions in that run.
    Returns a dict mapping every cell to its digit (1-9), or `None`
    if the puzzle has no solution."""
    cell_list = sorted(cells)
    cell_to_runs = defaultdict(list)
    for run_index, (run_cells, _target) in enumerate(runs):
        for cell in run_cells:
            cell_to_runs[cell].append(run_index)

    assignment = {}

    def consistent(cell, digit):
        for run_index in cell_to_runs[cell]:
            run_cells, target = runs[run_index]
            assigned_digits = [assignment[c] for c in run_cells if c in assignment]

            if digit in assigned_digits:
                return False

            total = sum(assigned_digits) + digit
            if total > target:
                return False
            if len(assigned_digits) + 1 == len(run_cells) and total != target:
                return False

        return True

    def backtrack(index):
        if index == len(cell_list):
            return True

        cell = cell_list[index]
        for digit in range(1, 10):
            if consistent(cell, digit):
                assignment[cell] = digit
                if backtrack(index + 1):
                    return True
                del assignment[cell]

        return False

    if backtrack(0):
        return dict(assignment)
    return None
