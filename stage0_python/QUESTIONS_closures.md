# Closures: check your understanding

We'll go through these at the start of the next session. Answer **without running the code first**.
Write down your prediction and a one-line reason, then run the snippet in the REPL to check.
If you like, put your answers in `notes/stage0.md`.

---

**Q1. Two counters.**
`a = make_counter()` and `b = make_counter()`. Why does calling `a()` not change what `b()`
returns? Answer in terms of how many variables called `i` exist, and when each one is created.

**Q2. Assigning after the function is created.** What does this print?

```python
def outer():
    x = 1
    def inner():
        return x
    x = 2
    return inner

print(outer()())
```

**Q3. Late binding without a lambda.** What does this print? (The loop is at module level,
not inside a function.)

```python
fs = []
for i in range(3):
    def f():
        return i
    fs.append(f)

i = 10
print([f() for f in fs])
```

**Q4. Reading vs. assigning.**
Your multiplier lambdas use the outer `i` without `nonlocal`, but `make_counter` needs
`nonlocal`. What's the rule? When does Python treat a name inside a function as local?

**Q5. Spot the bug.** What happens on `add(5)`, and which single line would fix it?

```python
def make_accumulator():
    total = 0
    def add(n):
        total += n
        return total
    return add

add = make_accumulator()
add(5)
```

**Q6. Function vs. call.** Using your `make_counter`, what is the value or type of each
of these, and what happens on the last line?

```python
c1 = make_counter
c2 = make_counter()
c3 = make_counter()()
c1()
```

**Q7. Why didn't `a = i` work?**
In your first attempt at `make_multipliers_fixed` you wrote `a = i` inside the loop.
Explain why it would work in C# but not in Python, and why `lambda x, i=i: x * i` *does*
work in Python.

**Q8. Route A vs. Route B.**
In the `i=i` version, what happens if someone calls `fs[1](10, 5)`? Can that happen with the
factory-function version (`make_multiplier(i)`)? Which version would you prefer in
production code, and why?

---

## Still-open stage 0 check questions (from README)

1. Why is `__radd__` needed? Describe exactly what Python does when it evaluates `2 + v`.
3. Why did `sum([v1, v2])` need `__radd__`, even though you never wrote `0 + v` yourself?
