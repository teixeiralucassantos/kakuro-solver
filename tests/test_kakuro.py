from kakuro_solver import solve


def _validate(cells, runs, assignment):
    if assignment is None:
        return False
    if set(assignment.keys()) != set(cells):
        return False
    if any(not (1 <= d <= 9) for d in assignment.values()):
        return False
    for run_cells, target in runs:
        digits = [assignment[c] for c in run_cells]
        if len(set(digits)) != len(digits):
            return False
        if sum(digits) != target:
            return False
    return True


class TestBasicSolving:
    def test_a_simple_cross_of_two_runs_sharing_a_cell_is_solved(self):
        cells = [(0, 0), (0, 1), (1, 0)]
        runs = [
            ([(0, 0), (0, 1)], 4),
            ([(0, 0), (1, 0)], 3),
        ]
        result = solve(cells, runs)
        assert _validate(cells, runs, result)

    def test_a_three_cell_run_summing_to_six_uses_exactly_one_two_three(self):
        """The only way to pick 3 distinct digits from 1-9 that
        sum to 6 is {1, 2, 3} - a hand-verifiable ground truth."""
        cells = [(0, 0), (0, 1), (0, 2)]
        runs = [([(0, 0), (0, 1), (0, 2)], 6)]
        result = solve(cells, runs)
        assert _validate(cells, runs, result)
        assert sorted(result.values()) == [1, 2, 3]

    def test_a_tight_shared_cell_constraint_is_solved_correctly(self):
        """Both runs sharing the corner cell require their pair to
        sum to 17, which forces {8, 9} in both runs - a case where
        the shared cell's value is heavily constrained from both
        directions simultaneously."""
        cells = [(0, 0), (0, 1), (1, 0)]
        runs = [
            ([(0, 0), (0, 1)], 17),
            ([(0, 0), (1, 0)], 17),
        ]
        result = solve(cells, runs)
        assert _validate(cells, runs, result)


class TestUnsolvablePuzzles:
    def test_a_sum_too_small_for_two_distinct_positive_digits_is_unsolvable(self):
        """The minimum possible sum of 2 distinct digits from 1-9
        is 1+2=3, so a run requiring a sum of 1 can never be
        satisfied."""
        cells = [(0, 0), (0, 1)]
        runs = [([(0, 0), (0, 1)], 1)]
        assert solve(cells, runs) is None


class TestAssignmentValidity:
    def test_every_solution_satisfies_distinctness_and_sum_for_every_run(self):
        """The core correctness property: whatever assignment the
        solver returns, every run it's checked against must have
        distinct digits summing exactly to its clue."""
        cells = [(0, 0), (0, 1), (1, 0)]
        runs = [
            ([(0, 0), (0, 1)], 4),
            ([(0, 0), (1, 0)], 3),
        ]
        result = solve(cells, runs)
        assert _validate(cells, runs, result)
