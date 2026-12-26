"""Stage 0, task 3: a first matplotlib plot.

Implement linspace, run `python test_plot.py`, then implement plot_square and
run `python exercise_plot.py` to see the plot.
"""


def linspace(start, stop, n):
    """Return n evenly spaced floats from start to stop, both included.

    linspace(-3, 3, 7) -> [-3.0, -2.0, -1.0, 0.0, 1.0, 2.0, 3.0]
    Assume n >= 2.
    """
    xs = []
    step = (stop - start) / (n - 1)
    return [xs.append(start + k * step) for k in range(n)]

def plot_square():
    """Plot f(x) = x**2 for x in [-3, 3], with axis labels and a title.

    Use linspace for the x values and a list comprehension for the y values.
    """
    import matplotlib.pyplot as plt  # imported here so test_plot.py runs without matplotlib

    # TODO
    raise NotImplementedError


if __name__ == "__main__":
    plot_square()
