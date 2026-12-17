"""Stage 0, task 1: a 2D vector with operator overloading.

Implement every method marked TODO. Run `python test_vec2.py` to check your work.
"""


class Vec2:
    def __init__(self, x, y):
        self.x = x
        self.y = y 

    def __repr__(self):
        return f"Vec2({self.x}, {self.y})"

    def __add__(self, other):
        """self + other. `other` is a Vec2 or a number (added to both components)."""
        # TODO
        raise NotImplementedError

    def __radd__(self, other):
        """other + self, when `other` is a number. Predict first (see README) before writing this."""
        # TODO
        raise NotImplementedError

    def __mul__(self, scalar):
        """self * scalar, where scalar is a number."""
        # TODO
        raise NotImplementedError

    def __rmul__(self, scalar):
        """scalar * self."""
        # TODO
        raise NotImplementedError

    def __neg__(self):
        """-self."""
        # TODO
        raise NotImplementedError

    def __sub__(self, other):
        """self - other. `other` is a Vec2 or a number."""
        # TODO
        raise NotImplementedError

    def __rsub__(self, other):
        """other - self, when `other` is a number."""
        # TODO
        raise NotImplementedError
