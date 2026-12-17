"""Tests for linspace in exercise_plot.py. Run: python test_plot.py"""

import math
import sys

from exercise_plot import linspace

results = []


def check_list_close(name, expected, compute, tol=1e-12):
    """Run compute(), compare element-wise with expected (within tol), print PASS/FAIL."""
    actual = None
    try:
        actual = compute()
        assert len(actual) == len(expected)
        assert all(math.isclose(a, e, abs_tol=tol) for a, e in zip(actual, expected))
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


check_list_close("linspace(-3, 3, 7)", [-3, -2, -1, 0, 1, 2, 3], lambda: linspace(-3, 3, 7))
check_list_close("linspace(0, 1, 5)", [0, 0.25, 0.5, 0.75, 1], lambda: linspace(0, 1, 5))
check_list_close("linspace(0, 1, 2)", [0, 1], lambda: linspace(0, 1, 2))
check_list_close("linspace(2, -2, 3)  (decreasing)", [2, 0, -2], lambda: linspace(2, -2, 3))
check_list_close("linspace(-3, 3, 101): 101 points, first -3, last 3",
                 [101, -3, 3],
                 lambda: [len(linspace(-3, 3, 101)), linspace(-3, 3, 101)[0], linspace(-3, 3, 101)[-1]])

passed = sum(results)
print(f"\n{passed}/{len(results)} passed")
sys.exit(0 if passed == len(results) else 1)
