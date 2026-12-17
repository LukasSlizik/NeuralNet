"""Stage 0, task 2: closures and late binding.

Implement every function marked TODO. Run `python test_closures.py` to check your work.
"""


def make_multipliers_late():
    """Return a list of 3 functions, built in a `for i in range(3)` loop.

    The function created on iteration i is *meant* to compute x * i.
    Use i directly inside a lambda or nested def. Don't try to fix anything here:
    this version is supposed to show the surprise.
    """
    # TODO
    raise NotImplementedError


def make_multipliers_fixed():
    """Same as above, but each function really keeps its own i: [0*x, 1*x, 2*x]."""
    # TODO
    raise NotImplementedError


def make_counter():
    """Return a function that returns 1, 2, 3, ... on successive calls.

    The count lives in a local variable of make_counter, not in a global or a class.
    """
    # TODO
    raise NotImplementedError


if __name__ == "__main__":
    # Predict the output before running this file.
    print("late: ", [f(10) for f in make_multipliers_late()])
    print("fixed:", [f(10) for f in make_multipliers_fixed()])
