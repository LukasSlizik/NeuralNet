"""Tests for exercise_vec2.py. Run: python test_vec2.py"""

import sys

from exercise_vec2 import Vec2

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


def xy(v):
    """Turn a Vec2 into an (x, y) tuple so we can compare without needing __eq__."""
    return (v.x, v.y)


# --- construction and repr ---
check("Vec2(1, 2) stores x and y", (1, 2), lambda: xy(Vec2(1, 2)))
check("repr(Vec2(1, 2))", "Vec2(1, 2)", lambda: repr(Vec2(1, 2)))
check("repr(Vec2(1.5, -2))", "Vec2(1.5, -2)", lambda: repr(Vec2(1.5, -2)))

# --- addition ---
check("Vec2(1, 2) + Vec2(3, 4)", (4, 6), lambda: xy(Vec2(1, 2) + Vec2(3, 4)))
check("Vec2(1, 2) + 5", (6, 7), lambda: xy(Vec2(1, 2) + 5))
check("v + 0 gives the same components", (1, 2), lambda: xy(Vec2(1, 2) + 0))
check("5 + Vec2(1, 2)  (needs __radd__)", (6, 7), lambda: xy(5 + Vec2(1, 2)))
check("sum([Vec2(1,2), Vec2(3,4), Vec2(5,6)])", (9, 12),
      lambda: xy(sum([Vec2(1, 2), Vec2(3, 4), Vec2(5, 6)])))


def add_does_not_mutate():
    a, b = Vec2(1, 2), Vec2(3, 4)
    _ = a + b
    return (xy(a), xy(b))


check("a + b leaves a and b unchanged", ((1, 2), (3, 4)), add_does_not_mutate)
check("a + b returns a Vec2", True, lambda: isinstance(Vec2(1, 2) + Vec2(3, 4), Vec2))

# --- multiplication by a scalar ---
check("Vec2(1, 2) * 3", (3, 6), lambda: xy(Vec2(1, 2) * 3))
check("3 * Vec2(1, 2)  (needs __rmul__)", (3, 6), lambda: xy(3 * Vec2(1, 2)))
check("0.5 * Vec2(4, -2)", (2.0, -1.0), lambda: xy(0.5 * Vec2(4, -2)))

# --- negation and subtraction ---
check("-Vec2(1, -2)", (-1, 2), lambda: xy(-Vec2(1, -2)))
check("Vec2(5, 7) - Vec2(1, 2)", (4, 5), lambda: xy(Vec2(5, 7) - Vec2(1, 2)))
check("Vec2(5, 7) - 1", (4, 6), lambda: xy(Vec2(5, 7) - 1))
check("10 - Vec2(1, 2)  (needs __rsub__)", (9, 8), lambda: xy(10 - Vec2(1, 2)))

# --- combined expression ---
check("2 * Vec2(1, 1) - Vec2(0, 3) + 1", (3, 0),
      lambda: xy(2 * Vec2(1, 1) - Vec2(0, 3) + 1))

passed = sum(results)
print(f"\n{passed}/{len(results)} passed")
sys.exit(0 if passed == len(results) else 1)
