# Lesson 8 · Functions

**Time:** ~35 minutes

## The idea

A **function** is a named, reusable block of code. You write the steps once and then call the function by name whenever you need them. You've been *using* functions since Lesson 0 (`print()`, `len()`). Now you'll *write* your own.

### 1. Defining and calling

```py
def greet(name):                 # "name" is a parameter: a placeholder
    print(f"Hello, {name}!")

greet("Ada")                     # "Ada" is the argument: the real value
greet("Grace")
```

Nothing runs when Python reads a `def`. It just remembers the steps. The code inside runs each time you **call** the function.

### 2. `return` vs. `print`

```py
def area(width, height):
    return width * height        # hands a value BACK to whoever called it

room = area(12, 10)              # room is now 120
print(room + area(3, 4))         # 132: you can use the result in more math
```

`print` only *shows* a value on the screen. `return` *gives it back* so the rest of your program can use it. A function with no `return` gives back `None`.

### 3. Default parameter values

```py
def pace(minutes, miles=1):
    return minutes / miles

print(pace(24, 3))   # 8.0
print(pace(9))       # 9.0, because miles defaults to 1
```

### 4. Scope: variables live inside their function

```py
def double(x):
    result = x * 2               # result only exists inside double()
    return result

print(double(5))                 # 10
# print(result)                  -> NameError: result isn't defined out here
```

This is a feature, not a bug. Every function gets its own private workspace, so two functions can both use a variable called `total` without interfering with each other.

### 5. Docstrings

```py
def c_to_f(c):
    """Convert Celsius to Fahrenheit."""
    return c * 9 / 5 + 32
```

The string right under `def` explains what the function does. VS Code shows it when you hover over the function's name.

## Exercise: three small tools

Write these three functions in `exercise.py`. Each one must **return** its answer, not print it. The tests at the bottom of the file check your work.

1. `c_to_f(c)` converts Celsius to Fahrenheit (F = C × 9/5 + 32).
2. `is_even(n)` returns `True` if `n` is even, and `False` otherwise.
3. `mile_pace(minutes, miles)` returns the pace per mile as a string like `"8:30"`. Example: 25.5 minutes for 3 miles is 8.5 minutes per mile, which is `"8:30"`.

**Expected output** (once all three work)
```
All tests passed!
```

Hint for `mile_pace`: split the pace into whole minutes and leftover seconds with `int()` and `round()`, then use `:02d` in an f-string to pad the seconds: `f"{5:02d}"` is `"05"`.

## Check yourself

<details>
<summary>What does <code>x = print("hi")</code> store in <code>x</code>?</summary>

`None`. `print` shows text but doesn't return anything.
</details>

<details>
<summary>What's the difference between a parameter and an argument?</summary>

The **parameter** is the name in the `def` line (`width`). The **argument** is the actual value you pass in when you call it (`12`).
</details>

## Watch

- **MIT 6.100L** (Ana Bell, MIT OpenCourseWare): [Lecture 7: Decomposition, Abstraction, and Functions](https://www.ocw.mit.edu/courses/6-100l-introduction-to-cs-and-programming-using-python-fall-2022/resources/6100l-lecture-7-multi_mp4/), [Lecture 8: Functions as Objects](https://www.ocw.mit.edu/courses/6-100l-introduction-to-cs-and-programming-using-python-fall-2022/resources/6100l-lecture-8-version-2_mp4/)
- **Harvard CS50P** (David Malan): [Lecture 0: Functions, Variables](https://cs50.harvard.edu/python/weeks/0/)
- **CS50P shorts** (one topic each): [Functions](https://cs50.harvard.edu/python/shorts/functions/), [Return Values](https://cs50.harvard.edu/python/shorts/return_values/), [Side Effects](https://cs50.harvard.edu/python/shorts/side_effects/)

## Go deeper

OpenStax, [*Introduction to Python Programming*](https://openstax.org/details/books/introduction-python-programming): §6.1 Defining functions, §6.3 Variable scope, §6.4 Parameters, §6.5 Return values.
