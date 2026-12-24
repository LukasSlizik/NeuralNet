"""Stage 0, task 2: closures and late binding.

Implement every function marked TODO. Run `python test_closures.py` to check your work.
"""


def make_multipliers_late():
    results = []
    for i in range(3):
        results.append(lambda x: x * i)

    return results

def make_multipliers_fixed():
    return [lambda x, i=i: x * i for i in range(3)]

def make_counter():
    """Return a function that returns 1, 2, 3, ... on successive calls.

    The count lives in a local variable of make_counter, not in a global or a class.
    """
    i = 0
    def next_value():
        nonlocal i
        i += 1
        return i
    
    return next_value
    

if __name__ == "__main__":
    # Predict the output before running this file.
    print("late: ", [f(10) for f in make_multipliers_late()])
    print("fixed:", [f(10) for f in make_multipliers_fixed()])
