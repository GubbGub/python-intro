# Lesson 5 · Conditionals

**Time:** ~30 minutes

## The idea

So far every line of a program has run, top to bottom, every time. **Conditionals** let a program make decisions: it runs a block of code only *if* a condition is `True`.

### 1. Comparisons produce `True` or `False`

| Operator | Means | Example | Result |
|---|---|---|---|
| `==` | equal to | `3 == 3` | `True` |
| `!=` | not equal to | `3 != 4` | `True` |
| `<` `>` | less / greater than | `5 < 2` | `False` |
| `<=` `>=` | less / greater than or equal | `5 >= 5` | `True` |

**`=` vs `==`:** one equals sign *stores* a value (`x = 5`). Two equals signs *ask a question* (`x == 5`). Mixing them up is the most common beginner bug.

### 2. `if` / `elif` / `else`

```py
temp = 78

if temp >= 85:
    print("Hot. Run early.")
elif temp >= 65:
    print("Nice running weather.")
else:
    print("Bring a jacket.")
```

- The **colon** `:` starts a block, and the **indented** lines under it are the block. Python uses indentation (4 spaces) the way other languages use curly braces.
- Python checks the conditions **top to bottom** and runs **only the first one that's true**. Then it skips the rest.
- `elif` ("else if") and `else` are optional. `else` catches everything that didn't match.

**Why order matters:** `temp = 90` also satisfies `temp >= 65`. Because `>= 85` is checked first, it wins. Put the most specific condition first.

### 3. Combining conditions: `and`, `or`, `not`

```py
age = 17
has_permit = True

if age >= 16 and has_permit:
    print("You can drive with a licensed adult.")

if not has_permit:
    print("Get a permit first.")

if 0 <= age <= 120:          # Python lets you chain comparisons
    print("That's a valid age.")
```

- `and`: both sides must be true.
- `or`: at least one side must be true.
- `not`: flips `True` and `False`.

## Exercise: grade converter

Ask for a test score and print its letter grade: 90 and up is an A, 80 and up a B, 70 and up a C, 60 and up a D, and anything lower an F. If the score is below 0 or above 100, print `Not a valid score` instead.

**Expected output** (three separate runs)
```
Score: 93
A
```
```
Score: 61
D
```
```
Score: 104
Not a valid score
```

## Check yourself

<details>
<summary>Why would checking <code>score >= 60</code> first be a bug?</summary>

A score of 95 is also `>= 60`, so it would print `D` and skip every other branch. Only the first true branch runs, so start from the strictest condition (90) and work down.
</details>

<details>
<summary>What does <code>if x = 5:</code> do?</summary>

It's a `SyntaxError`. `=` assigns a value and can't be used as a question. You meant `if x == 5:`.
</details>

## Watch

- **MIT 6.100L** (Ana Bell, MIT OpenCourseWare): [Lecture 2: Strings, Input/Output, and Branching](https://www.ocw.mit.edu/courses/6-100l-introduction-to-cs-and-programming-using-python-fall-2022/resources/6100l-lecture-2-multi-version-4_1_mp4/)
- **Harvard CS50P** (David Malan): [Lecture 1: Conditionals](https://cs50.harvard.edu/python/weeks/1/)
- **CS50P shorts** (one topic each): [Conditionals](https://cs50.harvard.edu/python/shorts/conditionals/), [Boolean Expressions](https://cs50.harvard.edu/python/shorts/boolean_expressions/)

## Go deeper

OpenStax, [*Introduction to Python Programming*](https://openstax.org/details/books/introduction-python-programming): §4.1 Boolean values, §4.2 If-else statements, §4.3 Boolean operations, §4.5 Chained decisions.
