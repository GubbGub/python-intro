# Lesson 10 · Errors

**Time:** ~30 minutes

## The idea

Errors aren't failures. They're Python telling you exactly what went wrong and where. This lesson covers two skills: **reading** an error message, and **handling** errors you expect so your program doesn't crash.

### 1. Reading a traceback: start from the bottom

```
Traceback (most recent call last):
  File "pace.py", line 4, in <module>
    pace = minutes / miles
           ~~~~~~~~^~~~~~~
ZeroDivisionError: division by zero
```

1. **The last line** tells you *what* happened: the error's type (`ZeroDivisionError`) and a message.
2. **The line above it** shows you *where*: the file, the line number, and the code itself.
3. Everything above that is the trail of function calls that led there. It's useful once your programs have many functions.

| Error | Usually means |
|---|---|
| `SyntaxError` | Python can't read the code: a missing `:`, an unclosed quote or parenthesis |
| `NameError` | You used a name that doesn't exist yet, often a typo |
| `TypeError` | You mixed types, like `"4" + 1` |
| `ValueError` | Right type, wrong value, like `int("abc")` |
| `IndexError` | A list index past the end |
| `KeyError` | A dictionary key that isn't there |
| `ZeroDivisionError` | You divided by zero |

### 2. Handling errors with `try` / `except`

```py
text = input("Miles: ")
try:
    miles = float(text)               # this line might fail
    print(f"Pace: {24 / miles:.1f} min/mi")
except ValueError:
    print("That's not a number.")
except ZeroDivisionError:
    print("Miles can't be zero.")
```

Python *tries* the indented block. If one of the listed errors happens, it jumps to the matching `except` instead of crashing.

**Catch specific errors.** A bare `except:` catches *everything*, including typos in your own code, and then hides them from you.

### 3. The "keep asking" pattern

```py
while True:
    try:
        age = int(input("Age: "))
        break                         # only reached if int() worked
    except ValueError:
        print("Please type a whole number.")
```

## Exercise: bulletproof input

Write a function `get_int(prompt, low, high)` that keeps asking until the user types a whole number between `low` and `high`, inclusive, and then returns it. Use it to ask for a number of miles from 1 to 100.

**Expected output** (the user types `abc`, then `0`, then `3`)
```
Miles (1-100): abc
That's not a whole number. Try again.
Miles (1-100): 0
Enter a number from 1 to 100.
Miles (1-100): 3
Got it: 3 miles.
```

## Check yourself

<details>
<summary>Predict the error type: <code>[1, 2, 3][3]</code></summary>

`IndexError`. The valid indexes are 0, 1 and 2.
</details>

<details>
<summary>Predict the error type: <code>len(5)</code></summary>

`TypeError`. A number has no length; `len()` needs a sequence or collection.
</details>

<details>
<summary>Your traceback says line 12, but line 12 looks fine. Where else should you look?</summary>

At the line **just before** it. A missing closing parenthesis or quote often only gets noticed on the next line.
</details>

## Watch

- **MIT 6.100L** (Ana Bell, MIT OpenCourseWare): [Lecture 13: Exceptions and Assertions](https://www.ocw.mit.edu/courses/6-100l-introduction-to-cs-and-programming-using-python-fall-2022/resources/6100l-lecture-13-version-2_mp4/)
- **Harvard CS50P** (David Malan): [Lecture 3: Exceptions](https://cs50.harvard.edu/python/weeks/3/)
- **CS50P shorts** (one topic each): [Handling Exceptions](https://cs50.harvard.edu/python/shorts/handling_exceptions/), [Raising Exceptions](https://cs50.harvard.edu/python/shorts/raising_exceptions/), [Debugging](https://cs50.harvard.edu/python/shorts/debugging/)

## Go deeper

OpenStax, [*Introduction to Python Programming*](https://openstax.org/details/books/introduction-python-programming): §14.4 Handling exceptions, §14.5 Raising exceptions.
