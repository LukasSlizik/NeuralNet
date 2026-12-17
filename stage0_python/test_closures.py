"""Tests for exercise_closures.py. Run: python test_closures.py"""

import sys

from exercise_closures import make_counter, make_multipliers_fixed, make_multipliers_late

results = []


def check(name, expected, compute):
    """Run compute(), compare with expected, print PASS/FAIL."""
    actual = None
    try:
        actual = compute()
        assert actual == expected
    except AssertionError:
        print(f"FAIL  {name}\n        expected: {expected!r}\n        actual:   {actual!r}")
        results.append(False)
        return
    except Exception as e:
        print(f"FAIL  {name}\n        expected: {expected!r}\n        raised:   {type(e).__name__}: {e}")
        results.append(False)
        return
    print(f"PASS  {name}")
    results.append(True)


check("make_multipliers_late returns 3 functions", 3, lambda: len(make_multipliers_late()))
# This test checks that you reproduced the surprise. Run the exercise file and predict before you look here.
check("late binding: every function sees the final i", [20, 20, 20],
      lambda: [f(10) for f in make_multipliers_late()])

check("make_multipliers_fixed returns 3 functions", 3, lambda: len(make_multipliers_fixed()))
check("fixed: each function keeps its own i", [0, 10, 20],
      lambda: [f(10) for f in make_multipliers_fixed()])


def counter_sequence():
    c = make_counter()
    return [c(), c(), c()]


def two_independent_counters():
    a, b = make_counter(), make_counter()
    return [a(), a(), b(), a(), b()]


check("counter returns 1, 2, 3", [1, 2, 3], counter_sequence)
check("two counters don't share state", [1, 2, 1, 3, 2], two_independent_counters)

passed = sum(results)
print(f"\n{passed}/{len(results)} passed")
sys.exit(0 if passed == len(results) else 1)
