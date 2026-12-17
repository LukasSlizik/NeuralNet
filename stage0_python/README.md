# Stage 0: Python for C# developers

Goal: learn the Python features the `Value` class in stage 2 will need. That means operator
overloading, the "reflected" operators (`__radd__` and friends), closures, and a first plot.

Run any test with `python test_<name>.py` from this folder. Every test prints PASS or FAIL.
At the start, all of them fail. That's expected.

---

## Syntax you'll need (C# → Python)

| C# | Python | Notes |
|----|--------|-------|
| `class V { ... }` | `class V:` + indented body | indentation *is* the braces |
| constructor `public V(double x)` | `def __init__(self, x):` | `self` is explicit, always the first parameter |
| `this.x = x;` | `self.x = x` | no field declarations; assigning creates the attribute |
| `public static V operator +(V a, V b)` | `def __add__(self, other):` | instance method, not static |
| none | `def __radd__(self, other):` | called for `2 + v` when `int` doesn't know `V` |
| `ToString()` override | `def __repr__(self):` | what the REPL and `print` of a list show |
| `$"V({x})"` | `f"V({x})"` | f-strings |
| `x is V` | `isinstance(x, V)` | |
| lambda capturing a local | closure (nested `def` or `lambda`) | watch for late binding in loops |
| LINQ `Select`/`Where` | `[f(x) for x in xs if cond]` | list comprehension |
| `throw new NotImplementedException()` | `raise NotImplementedError` | |

Here is a minimal class with an ordinary method, so you can see the shape (it isn't the exercise):

```python
class Counter:
    def __init__(self, start):
        self.count = start

    def bump(self, by):
        self.count += by
        return self
```

---

## Task 1: `Vec2` (exercise_vec2.py, test_vec2.py)

A 2D vector with `x` and `y`. Implement the methods marked `# TODO`, in this order:

1. `__init__` and `__repr__`. `repr(Vec2(1, 2))` must be `"Vec2(1, 2)"`.
2. `__add__`. `other` can be a `Vec2` **or a plain number**. A number is added to both
   components, so `Vec2(1, 2) + 5` is `Vec2(6, 7)`. That isn't standard vector maths. It's
   here because the `Value` class will use the same "wrap the number" pattern.
3. **Before writing `__radd__`, predict first.** With only `__add__` in place, what does
   `5 + Vec2(1, 2)` do? Write your prediction down, then try it in the REPL:
   ```
   python
   >>> from exercise_vec2 import Vec2
   >>> 5 + Vec2(1, 2)
   ```
   Then implement `__radd__`.
4. `__mul__` (by a number) and `__rmul__`, so both `v * 2` and `2 * v` work.
5. `__neg__` (`-v`), `__sub__` (`v - w`, `v - 1`) and `__rsub__` (`1 - v`).
   Hint: can you express subtraction with operations you already have?

The tests also check that `sum([v1, v2, v3])` works.
**Predict first:** `sum` starts from `0`. Which of your methods does the first addition call?

---

## Task 2: Closures and late binding (exercise_closures.py, test_closures.py)

1. `make_multipliers_late()` builds a list of 3 functions in a `for i in range(3)` loop, where
   the function created on iteration `i` is meant to compute `x * i`. Use `i` directly inside a
   `lambda` or nested `def`.
   **Predict first:** what does `[f(10) for f in make_multipliers_late()]` return?
   Write it down, then run it.
2. `make_multipliers_fixed()` does the same, but each function must really keep its own `i`.
   There's more than one way to do it.
3. `make_counter()` returns a function that returns 1, 2, 3, ... on successive calls.
   You'll need the `nonlocal` keyword. Find out what it does.

C# comparison: C# has the same trap with `for (int i = 0; ...)` loops. C# 5 fixed it for
`foreach` only, by giving each iteration a fresh variable. Python never made that change.

---

## Task 3: First plot (exercise_plot.py, test_plot.py)

Install matplotlib once: `python -m pip install matplotlib`.

1. Implement `linspace(start, stop, n)`, which returns `n` evenly spaced floats from `start` to
   `stop`, both included. There's no NumPy, so you write it yourself, preferably as a list
   comprehension. You'll reuse it in stage 1.
2. Implement `plot_square()`, which plots f(x) = x² for x in [−3, 3] with axis labels and a title.
   Run `python exercise_plot.py` to see the result.

---

## Check questions

Answer these in your own words, either in chat or in `notes/stage0.md`:

1. Why is `__radd__` needed? Describe exactly what Python does when it evaluates `2 + v`.
2. What does a closure capture: the value or the variable? Use your `make_multipliers_late`
   result as evidence.
3. Why did `sum([v1, v2])` need `__radd__`, even though you never wrote `0 + v` yourself?
