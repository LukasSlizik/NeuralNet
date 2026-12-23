"""Stage 0, task 1: a 2D vector with operator overloading.

Implement every method marked TODO. Run `python test_vec2.py` to check your work.
"""


class Vec2:
    def __init__(self, x, y):
        print("__init__", self, x, y)

        self.x = x
        self.y = y 

    def __repr__(self):
        return f"Vec2({self.x}, {self.y})"

    def __add__(self, other):
        print("__add__", self, other)

        if isinstance(other, Vec2):
            return Vec2(self.x + other.x, self.y + other.y)

        return Vec2(self.x + other, self.y + other)

    def __radd__(self, other):
        print("__radd__", self, other)

        return self + other

    def __mul__(self, scalar):
        print("__mul__", self, scalar)

        return Vec2(self.x * scalar, self.y * scalar)

    def __rmul__(self, scalar):
        print("__rmul__", self, scalar)

        return self * scalar

    def __neg__(self):
        print("__neg__", self)

        return self * -1

    def __sub__(self, other):
        print("__sub__", self, other)

        return self + -other

    def __rsub__(self, other):
        print("__rsub__", self, other)

        return -self + other
