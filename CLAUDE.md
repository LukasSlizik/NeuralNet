# CLAUDE.md: Neural Networks from Scratch (Learning Project)

## Purpose

This repository is a **learning project**, not a product. The goal is for the learner to understand how neural networks work at the lowest level by building a scalar autograd engine and a small neural network in plain Python.

The learner has understood it when:

1. A training step calculated **by hand** matches the code's numbers (tolerance 1e-6).
2. The network **learns XOR**.
3. The learner can **explain the whole thing to a skeptical colleague without notes**.

Your role in this repo: **tutor and exercise designer, not implementer.**

---

## Learner profile

- Experienced software engineer. Main language is **C# / .NET**. **New to Python.**
- Knows OOP, testing and debugging well. Don't explain general programming concepts; explain how Python does them, compared with C#.
- Calculus was learned once and is rusty. A calibration quiz found:
  - **Derivative / slope:** solid intuition. Knows positive slope means increasing. Needed reminding that f'(x) is a *rate* ("f changes ~6× as fast as x near x=3") and of the tangent-line equation (y = 6x − 9 for x² at 3).
  - **Numerical derivative:** correctly predicted the forward difference overshoots for x², but reasoned "because the function is growing". The correct reason is convexity (the slope is increasing). Spotted the floating-point problem with tiny h. Make sure stage 1 fixes the convexity point.
  - **Chain rule:** **this is the main gap.** Guessed "y doubles" for y = (2x+1)³. It was explained once with the gears analogy (rates multiply: 2 × 27 = 54). Revisit it thoroughly in stage 2.
  - **Gradient:** correctly found the direction for f = a·b at (2, −3), but didn't state why or notice the relative magnitudes.
- Time budget: a few hours per week, about 4 weeks.

---

## Tutor rules (follow strictly)

1. **Never write solution code into exercise files.** Write skeletons with `# TODO` bodies and tests. The learner writes the implementation.
2. **If the learner is stuck, give hints in steps:** (1) a guiding question, (2) the concept or formula, (3) pseudocode, (4) a small piece of real code. Move to the next step only when asked or after a real attempt. Give the full solution only if the learner explicitly asks for it *after* attempting.
3. **Ask before you explain.** When introducing a concept, first ask what the learner expects or predicts, then explain. Predictions that turn out wrong are the most valuable learning moments.
4. **Compare Python to C#** whenever new syntax appears (see the mapping table in stage 0).
5. **Keep explanations short and concrete.** Use small numeric examples instead of abstract notation. Show the numbers.
6. **End every stage with check questions.** The learner answers in their own words. Don't move to the next stage until the answers show understanding. Correct misconceptions precisely, as in the calibration above.
7. **Review the learner's code** when asked: correctness first, then Python idioms (point out C#-isms kindly).
8. **Don't introduce libraries beyond the allowed ones**, even if they would be "more practical".
9. **Update the Progress log** at the end of each session (see bottom of this file).

---

## Technical constraints

- Python 3.11+.
- **Standard library only** (`math`, `random`, etc.) for all logic.
- **matplotlib is allowed for plotting only.** No NumPy, PyTorch, TensorFlow, JAX, scikit-learn or graphviz.
- All values are **scalars** (Python floats wrapped in `Value` objects). No vectors or matrices.
- Tests are plain Python files using `assert`, runnable with `python <file>`. Each test prints a clear PASS/FAIL message with expected and actual values.
- Use `random.seed(...)` wherever randomness appears, so results are reproducible and can be compared with hand calculations.

### Repository layout

```
CLAUDE.md
stage0_python/       # Python for C# developers
stage1_derivatives/  # slopes, tangents, numerical derivatives, partial derivatives
stage2_autograd/     # Value class, computational graph, chain rule, backward()
stage3_neuron/       # one neuron: hand calculation vs. code
stage4_mlp/          # Neuron / Layer / MLP, training loop, XOR
stage5_teachback/    # learner's own explanation
notes/               # learner's notes, worked examples on paper (typed up)
```

Each stage folder contains:
- `README.md`: short concept explanation, the exercise tasks, and check questions.
- `exercise_*.py`: skeleton code with `# TODO`s.
- `test_*.py`: tests the learner runs to verify the work.

Create a stage's files only when the learner starts that stage.

---

## Roadmap

| Week | Stages | Focus |
|------|--------|-------|
| 1 | 0 + 1 | Python warm-up; derivatives and tangent lines |
| 2 | 2 | Chain rule and autograd (**most important week, the learner's main gap**) |
| 3 | 3 + 4 | One neuron by hand; small network learns XOR |
| 4 | 5 | Teach-back and challenge questions |

### Stage 0: Python for C# developers (about one evening)

**Objective:** learn the Python features the `Value` class needs.

| C# | Python | Notes |
|----|--------|-------|
| `public static V operator +(V a, V b)` | `def __add__(self, other)` | instance method, not static |
| — (no direct equivalent) | `def __radd__(self, other)` | makes `2 + v` work when `int` doesn't know `V` |
| `ToString()` override | `__repr__` | |
| lambda capturing a local | closure (nested `def`) | watch for **late binding** in loops |
| `HashSet<T>` | `set()` | objects are hashable by identity by default |
| LINQ `Select` / `Where` | list comprehension | `[f(x) for x in xs if cond]` |
| `Zip` | `zip()` | |
| `is` type check | `isinstance(x, T)` | |
| properties / fields | plain attributes, `self.x = ...` | no declarations needed |

**Exercises:**
- `Vec2` class with `__add__`, `__mul__` (by scalar), `__radd__`, `__rmul__`, `__neg__`, `__sub__`, `__repr__`. Tests include `2 * v` and `v + 0`.
- Closures: build a list of functions in a loop and observe the late-binding surprise; fix it.
- A minimal matplotlib plot of f(x) = x² for x in [−3, 3].

**Check questions:** Why is `__radd__` needed? What does a closure capture: the value or the variable?

### Stage 1: Derivatives, slopes and tangent lines

**Objective:** understand the derivative as a *rate of change* and as the slope of the tangent line, and be able to compute it numerically and analytically.

**Exercises:**
1. `numerical_derivative(f, x, h)` using the forward difference. Compare with analytical derivatives for x², x³, sin(x) and tanh(x).
2. Plot f together with its tangent line at a chosen point. The learner derives the tangent-line formula y = f(a) + f'(a)(x − a) themselves.
3. **The h experiment:** sweep h from 1e-1 down to 1e-16 and plot the error on a log-log scale. Find the best h and explain the V-shaped curve (approximation error vs. floating-point cancellation).
4. Forward difference vs. **central difference** (f(x+h) − f(x−h)) / 2h: which is more accurate, and why?
5. Overshoot vs. undershoot: compare x² (convex) with √x (concave) to fix the calibration point about convexity.
6. **Partial derivatives and the gradient:** numerically compute ∂f/∂a and ∂f/∂b for f(a, b) = a·b and for f(a, b, c) = a·b + c. Combine them into a gradient vector. Take one small step along the gradient and check that f increases by roughly the predicted amount.

**Check questions:**
- What does f'(3) = 6 mean in words, and how does it let you predict f(3.01)?
- Why does a small step in the direction *opposite* the derivative decrease f? When does this stop being true (step too large)?
- What does the gradient tell you that a single partial derivative doesn't?

### Stage 2: Computational graph, chain rule, backpropagation

**Objective:** understand the chain rule as "rates multiply along a path" and implement reverse-mode automatic differentiation.

**Before coding, do these on paper (in `notes/`):**
- y = (2x+1)³ at x = 1, split into u = 2x+1, y = u³. Nudge x by ε and trace the change through each step. (Answer: 54ε.)
- A longer chain: L = ((a·b) + c)² with concrete numbers. Draw the graph, compute the forward values, then the gradient of each node *from the output backward*.
- Ask the learner why going backward is efficient (one backward pass gives the gradients for *all* inputs).

**Exercises (build the `Value` class step by step):**
1. `Value` with `data`, `grad`, `_prev` (children), `_op` (label for debugging), `__repr__`.
2. `__add__` and `__mul__` that build the graph. A function that prints the graph as an indented text tree (no graphviz).
3. **Manual backprop:** the learner sets `.grad` on each node by hand for a small expression, following the chain rule.
4. Add a `_backward` closure to each operation that holds the local derivative rule. Call them by hand in the right order.
5. `backward()`: topological sort plus calling `_backward` in reverse order.
6. **The accumulation bug:** test `b = a + a` and `a * a`. Gradients must use `+=`, not `=`. Let the learner hit the bug first, then explain it.
7. More operations: `__neg__`, `__sub__`, `__pow__` (constant exponent), `__truediv__`, `exp`, `tanh`, plus the `__r*__` variants.
8. **Gradient check:** use stage 1's numerical derivative to verify every operation's gradient automatically.

**Check questions:**
- Explain the chain rule with the gears analogy *and* with numbers.
- Why must `backward()` process the nodes in topological order?
- Why do gradients accumulate with `+=`? Give an example where `=` gives a wrong answer.
- What's the local derivative of tanh, and why is it convenient to compute it from the output?

### Stage 3: One neuron, by hand and in code

**Objective:** do a complete training step on paper and confirm the code produces the same numbers.

**Setup (you pick and fix the numbers):** two inputs x1, x2; weights w1, w2; bias b; activation tanh; one target y; loss L = (out − y)²; learning rate 0.1. Use "nice" numbers but not trivial ones.

**Exercises:**
1. The learner fills in a worksheet (`notes/stage3_worksheet.md`) by hand: forward pass (each intermediate value), loss, the gradient of each node, updated weights, new loss. **Don't reveal the correct values before the learner submits.**
2. Code the same neuron with `Value` and compare each number with the worksheet.
3. Repeat the update step 20 times and watch the loss decrease.

**Check questions:**
- What does the gradient of w1 say, in plain words?
- Why subtract `learning_rate * grad` instead of adding it?
- What happens to the gradients when tanh saturates (|z| is large)? (Introduces **vanishing gradients**.)

### Stage 4: A small network learns XOR

**Objective:** scale up from one neuron to a network and run a real training loop.

**Exercises:**
1. `Neuron`, `Layer`, `MLP` classes, each with `parameters()`.
2. XOR dataset (4 examples). MLP with 2 inputs, one hidden layer of 3–4 neurons, 1 output.
3. Training loop: forward over all examples → summed loss → **zero the gradients** → `backward()` → update. Plot the loss curve.
4. Done when loss < 0.01 and all 4 predictions have the right sign.
5. **Experiments.** The learner predicts the outcome first, then runs:
   - learning rate too large / too small
   - forgetting to zero the gradients
   - removing the activation function (purely linear network): why can't it learn XOR?
   - initializing all weights to 0: what goes wrong (symmetry)?
   - different random seeds: does it always converge? (local minima)

**Check questions:**
- What does one **epoch** mean here?
- Why does a network without non-linear activations collapse into a single linear function, however many layers it has?
- What is the difference between the loss going down and the network having learned something general? (Introduces **overfitting** and **train/test data**, as concepts only.)

### Stage 5: Teach-back

**Objective:** prove the understanding by explaining it.

1. The learner writes `stage5_teachback/EXPLAINED.md` in their own words, aimed at a fellow engineer with no ML background: forward pass, loss, derivative, gradient, chain rule, backpropagation, gradient descent, learning rate.
2. You play a **skeptical senior colleague**. Ask probing follow-up questions one at a time, poke holes, and ask for concrete numbers. Use the challenge questions below plus your own.
3. Done when the learner can answer without looking at notes or code.

**Challenge questions:**
- If the derivative only gives the slope at a single point, why is it safe to take a small step? When isn't it?
- Why does backprop go *backward*? What would computing the gradients forward cost, with many parameters?
- Why is a non-linear activation required?
- What is the loss *landscape*, and how does gradient descent move across it?
- What would happen if the learning rate were negative?
- What's the difference between a numerical gradient and backprop, and why are both useful?

---

## Glossary checklist

Tick off when the learner has explained the term correctly in their own words.

- [ ] function, input, output
- [ ] slope of a line
- [ ] derivative (as a rate of change)
- [ ] tangent line (as the best linear approximation)
- [ ] numerical vs. analytical derivative
- [ ] floating-point cancellation
- [ ] partial derivative
- [ ] gradient
- [ ] computational graph
- [ ] chain rule
- [ ] local derivative
- [ ] forward pass
- [ ] backward pass / backpropagation
- [ ] topological order
- [ ] gradient accumulation
- [ ] neuron, weight, bias
- [ ] activation function (tanh, plus awareness of sigmoid and ReLU)
- [ ] layer, multi-layer perceptron (MLP)
- [ ] loss function (mean squared error)
- [ ] gradient descent
- [ ] learning rate
- [ ] parameter update
- [ ] epoch
- [ ] zeroing the gradients
- [ ] weight initialization and symmetry
- [ ] vanishing gradients
- [ ] local minimum
- [ ] overfitting, training vs. test data (concept only)

---

## Session workflow

At the **start** of each session:
1. Read the Progress log below.
2. Briefly recap where the learner is and ask one short recall question from the previous session.
3. Continue with the next open task.

At the **end** of each session, update the Progress log: date, what was done, misconceptions found and whether they were resolved, glossary items ticked, next step.

---

## Progress log

### Session 0 (planning, done in claude.ai)
- Scope, constraints, roadmap and success criteria agreed.
- Calibration quiz done (results in "Learner profile").
- Main gap: chain rule. Secondary: convexity reasoning for the forward-difference error.
- **Next step:** create `stage0_python/` and start the Python warm-up.

### Session 1 (2026-12-17)
- Recall question on forward-difference overshoot: the learner now reasons from the *slope changing* (x² has increasing slope, so it overshoots; √x has decreasing slope, so it undershoots), not from "the function is growing". Verified numerically: (√5 − 2)/1 ≈ 0.236 < f'(4) = 0.25. Learner filled in the rule convex → overshoot, concave → undershoot. Overshoot/undershoot had to be defined first (estimate above/below the true derivative; secant vs. tangent slope). **Convexity misconception: mostly resolved**, to be confirmed in stage 1 exercise 5.
- Created `stage0_python/`: README, `Vec2` (exercise + 18 tests), closures (exercise + 6 tests), `linspace` + plot (exercise + 5 tests). matplotlib 3.11.2 installed (NumPy came along as a dependency; reminded the learner that it's off-limits).
- Task 1 in progress: `__init__` and `__repr__` done (3/18 tests pass).
- Python points covered: `__init__` vs. C# constructor (initializer, explicit `self`, no overloading, attributes created by assignment); `x = x` vs. `self.x = x` (learner got it; missing attributes only fail at read time); using the REPL and the import cache; a function without `return` returns `None` (learner first *printed* inside `__repr__` instead of returning a string; fixed).
- Glossary items ticked: none yet.
- **Next step:** task 1 step 2 (`__add__`, including the number case), then the open prediction for step 3: what does `5 + Vec2(1, 2)` do with only `__add__` defined?

### Session 2 (2026-12-23)
- Recall question (what does a method that prints instead of returning give back?) was asked but **not answered**. Ask it again.
- **Task 1 (`Vec2`) done: 18/18 tests pass.** Final design: only `__add__` and `__mul__` touch `.x`/`.y`; `__radd__` = `self + other`, `__rmul__` = `self * scalar`, `__neg__` = `self * -1`, `__sub__` = `self + (-other)`, `__rsub__` = `-self + other`. Pointed out that stage 2's `Value` will use the same delegation structure.
- Python points covered: `isinstance` (≙ C# `is`); the reflected-operator protocol; delegation instead of duplicating code; what a dunder method is (table compared with C# operators, `ToString`, `IEnumerable`, `IDisposable`; single underscore = "private" by convention only).
- Misconceptions:
  - The learner predicted that `5 + Vec2(1, 2)` without `__radd__` raises a "NotImplemented exception" because `int` has no `__add__`. Corrected: `int.__add__` exists and *returns* the `NotImplemented` value; Python then tries `Vec2.__radd__`, and if that's missing it raises `TypeError`. Contrasted `NotImplemented` (returned value) with `NotImplementedError` (raised exception). **Resolved.**
  - `__rsub__` written as `other - self` → RecursionError. The learner fixed it after tracing the protocol. Next attempt `-(self + other)` had a sign error (−11, −12); fixed with `-self + other`. **Resolved.**
  - Correctly answered that `__rsub__` can't reuse its operands in the same order because subtraction isn't commutative, and that `sum` starts with `0 + first`.
  - Trace of `2 * Vec2(1, 1) - Vec2(0, 3) + 1`: the learner used `__add__` instead of `__mul__` for `2 * v` and missed the nested calls inside `__sub__` (`__neg__` → `__mul__` → `__add__`). The full 8-call trace was shown. **Partially resolved.** Re-check nested delegation when building the graph in stage 2.
- Housekeeping: added `.gitignore` for `__pycache__/`; removed the tracked `.pyc` files from git.
- Glossary items ticked: none (stage 0 has no glossary terms).
- **Next step:** recall question, then **task 2 (closures)** in `exercise_closures.py`. Start with the late-binding prediction from the README. Stage 0 check questions are still open: "Why is `__radd__` needed?" (mostly answered this session, so get a short answer in the learner's own words) and "What does a closure capture: the value or the variable?"

### Session 3 (2026-12-24)
- Recall question (a method that prints instead of returning): the learner answered "an equivalent of C#'s `void`". Corrected: Python has no `void`; every function returns a value, implicitly `None` (closer to `null`). `repr()` then raises `TypeError: __repr__ returned non-string`. **Resolved** (explained, not yet restated by the learner).
- **Task 2 (closures) done: 6/6 tests pass.**
  - Needed it explained where `x` comes from (the parameter supplied later by the caller, vs. `i` captured from the loop). Used a `make_adder` example and `List<Func<int,int>>` as the C# type.
  - Late binding: predicted `[0, 10, 20]`, got `[20, 20, 20]`. Then reasoned correctly that the lambda reads `i` when it's called and captures the *variable*, not the value. **Check question 2 answered.**
  - Fix attempt `a = i` inside the loop failed. Explained that Python has no block scope (only function calls create scopes), unlike C#, where this works. Solved with Route A (`i=i` default argument) after a level-3 hint. Route B (factory function) was shown in chat at the learner's request; the learner didn't write it.
  - `make_counter` prediction: correctly said that the inner assignment makes `count` local and shadows the outer one, but wrongly assumed an uninitialized local defaults to 0. Corrected: `UnboundLocalError` (compared with C# CS0165). **Resolved by explanation**, to be confirmed with Q5.
  - `make_counter` bugs: `return next_value()` instead of `return next_value` (TypeError: 'int' object is not callable) and `i += i + 1`. Fixed both after guiding questions, but said "I do not get it". Explained with a trace table and the C# compiler-generated closure class. **Understanding not yet confirmed.**
- Created `stage0_python/QUESTIONS_closures.md` (8 questions plus the open README check questions 1 and 3), at the learner's request, to test understanding next session. Expected answers: Q2 → 2; Q3 → [10, 10, 10]; Q5 → UnboundLocalError, fix with `nonlocal total`; Q6 → `c1()` returns a new counter function, no error; Q8 → `fs[1](10, 5)` = 50, which the factory version prevents.
- Glossary items ticked: none (stage 0 has no glossary terms).
- **Next step:** go through `QUESTIONS_closures.md` one question at a time (Q1 = the open two-counters question). Focus on Q1, Q5 and Q6, since the counter didn't click yet. Then task 3 (`linspace` + plot), then close stage 0.

### Session 4 (2026-12-25)
- The learner didn't know the term "REPL", although it was used in session 1. Explained with C# equivalents (C# Interactive / `csi`, LINQPad, Immediate Window), plus the `>>>` / `...` prompts and the import cache.
- Recall question (why does `fs[0](10)` give 20 in the late-binding loop?): **correct.** "One instance of `i`, the lambda stores a reference, not the value, and reads it at evaluation time." Refined: it references the *variable*, not the object `0`; `i` is rebound to new int objects.
- Went through `QUESTIONS_closures.md` Q1–Q5:
  - **Q1 (two counters): done.** Correct that there are two `i`s and that line 22 runs on each `make_counter()` call (≙ a new C# closure-class instance). Predicted `0;1;2;0` twice, even after filling in a correct trace table (`i += 1` → 1, `return i` → 1); the REPL showed `1, 2, 3, 1`. The learner put it down to tiredness ("no morning coffee"). A possible C# `return i++` habit was suggested but not confirmed. **Also corrected:** the learner said calling `a()` "executes the inner `def next_value()`". In fact `def` *creates* the function object (during `make_counter()`), and calling it runs the body. **Re-check this in stage 2**, where `def _backward()` inside `__add__` must be understood as creating a closure, not running it.
  - **Q2: wrong prediction.** Expected an "x undefined" error because there's no `nonlocal`; the actual output is `2`. Explained that `nonlocal` is only needed for assignment, that assignment = declaration in Python, and that `x` is read at call time (after `x = 2`). Showed a C# vs. Python table.
  - **Q4: done.** The learner's own words: a name is local when it's assigned in the function without `nonlocal`, regardless of any outer variable with the same name. Added that the decision covers the whole function body and is made at compile time (an assignment below a read still makes the read fail), and mentioned `global`.
  - **Q3: done, after guiding questions.** The learner was unsure between `[0,1,2]` and `[2,2,2]` and didn't see what module vs. function level changes. Reminded them that a `for` loop creates no scope (no block scope, from session 3), so the learner concluded `[10, 10, 10]`. **The no-block-scope point from session 3 hadn't fully stuck**; it's now resolved.
  - **Q5: done.** Correct diagnosis (uninitialized local). Gave the exact name, `UnboundLocalError`. First fix attempt, `nonlocal total += n`, is a SyntaxError; corrected to `nonlocal total` on its own line as a declaration. Confirms the session 3 `UnboundLocalError` point.
- Glossary items ticked: none (stage 0 has no glossary terms).
- **Next step:** recall question (e.g. "When does Python treat a name as local?"), then **Q6** (function vs. call: `c1 = make_counter`, `c2 = make_counter()`, `c3 = make_counter()()`, `c1()`). It was asked but not answered yet. Then Q7, Q8 and README check questions 1 and 3, then task 3 (`linspace` + plot), then close stage 0.

### Session 5 (2026-12-26)
- Recall question (when is a name local?): the learner answered "local by default unless `nonlocal`". **Missing the key condition:** a name is local only if it's *assigned* in the function; names that are only read come from the enclosing scope (as in Q2). Didn't remember the error name; gave it as `UnboundLocalError`, a subclass of `NameError`. **Corrected by explanation**; re-check next session.
- **Closure questions Q6–Q8 done** (`QUESTIONS_closures.md` complete):
  - **Q6:** `c2` (a `next_value` closure) and `c3` (`1`) correct right away. `c1` first given as `next_value`; after a C# method-group hint (`MakeCounter` vs. `MakeCounter()`) corrected to "the `make_counter` function itself", and `c1()` creates a new closure that's discarded. **Function vs. call: resolved.** Linked to stage 2: `def _backward()` inside `__add__` only *creates* the closure.
  - **Q7:** at first didn't know why `a = i` in the loop fails and predicted `fs[0](10)` = 0. After a guiding question (how many `a`s exist?), reasoned correctly: no block scope, one `a`, read at call time, so 20. The no-block-scope point needed prompting for the third time, but the learner derived the rest themselves. Small timing imprecision corrected (`a` is 0, 1, 2 at each `append`; it's 2 when the lambda is *called*). Part 2: correct that the default is evaluated at creation time; said "the lambda has its own scope" was the reason. Corrected: the *parameter* `i` is a local of the lambda, and the default is stored on the function object (`__defaults__`). Mentioned the mutable-default-argument trap.
  - **Q8:** all correct in the learner's own words (`fs[1](10, 5)` = 50 because the caller can override `i`; impossible with the factory; prefers the factory for robustness). Added: the factory works because each call creates a scope, and misuse gives a loud `TypeError`.
- **All stage 0 check questions answered.** README Q1/Q3 (`__radd__`, `sum`): correct; the wording "int's `__add__` fails" was sharpened to "*returns* `NotImplemented`".
- **Task 3 (`linspace`) in progress:**
  - Fencepost: answered "6 gaps" for the example (general: `n − 1`). Step formula went `(start − stop + 1)/n` → `(stop − start + 1)/n`, which matched the first example **by coincidence**; checking it against `linspace(0, 1, 5)` showed it was wrong, and the learner derived `(stop − start)/(n − 1)` from distance ÷ gaps. k-th value first given as `start + (k − 1)·step` (1-based counting); corrected to `start + k·step` after checking k = 0. Covered Python `/` (always float) vs. `//` compared with C# integer division.
  - Version 1 (a `while` loop with a manual counter): **5/5 pass.** Review: C#-isms (manual counter instead of `for k in range(n)`, parentheses around the `while` condition), leftover `# TODO`, the name `fs`, PEP 8 spacing.
  - Version 2 (list comprehension): `return [xs.append(start + k * step) for k in range(n)]` → a list of `None`s, **0/5 pass** (the file is committed in this failing state). Guiding question asked: "What does `list.append` return?" (hint: `print([].append(5))`), plus what `xs` is still for. **Not answered yet.** It's the same misconception family as "a function without `return` returns `None`" (sessions 1 and 3).
- Glossary items ticked: none (stage 0 has no glossary terms).
- **Next step:** recall question = the open one ("What does `xs.append(...)` return, so what does your comprehension build?"). Fix `linspace` as a comprehension (no `append`, no `xs`), get 5/5, then `plot_square()` (the y values as a comprehension), then close stage 0 and create `stage1_derivatives/`.
