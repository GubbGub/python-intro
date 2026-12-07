# Lesson 6 · Loops

**Time:** ~35 minutes

## The idea

A **loop** repeats a block of code so you don't have to copy and paste it. Python has two kinds:

- **`for`** goes through a sequence **one item at a time**. Use it when you know what you're looping over.
- **`while`** keeps going **as long as a condition is true**. Use it when you don't know in advance how many times you'll repeat.

### 1. `for` loops and `range()`

```py
for letter in "run":
    print(letter)          # r, then u, then n

for i in range(5):         # 0, 1, 2, 3, 4
    print(i)

for i in range(2, 11, 2):  # start at 2, stop BEFORE 11, step by 2
    print(i)               # 2, 4, 6, 8, 10
```

`range(start, stop, step)` stops **before** `stop`, just like slicing in Lesson 2. That's why `range(5)` gives exactly 5 numbers.

### 2. The accumulator pattern

Start a variable *before* the loop, and update it *inside* the loop. This is how you total, count or build anything.

```py
total = 0
for n in range(1, 101):
    total += n
print(total)               # 5050
```

Sanity check: Gauss's trick pairs 1 + 100, 2 + 99 and so on. That's 50 pairs of 101, which is 5050.

### 3. `while` loops

```py
countdown = 3
while countdown > 0:
    print(countdown)
    countdown -= 1         # without this line, the loop never ends
print("Go!")
```

If nothing inside a `while` loop ever makes its condition false, it runs forever. Press **Ctrl + C** in the terminal to stop it.

### 4. `break` and `continue`

- `break` leaves the loop immediately.
- `continue` skips the rest of *this* pass and jumps to the next one.

```py
for n in range(1, 10):
    if n % 2 == 0:
        continue           # skip even numbers
    if n > 7:
        break              # stop completely
    print(n)               # 1, 3, 5, 7
```

## Exercise: the 3n + 1 problem

Take any positive whole number `n`. If it's even, halve it. If it's odd, triple it and add 1. Repeat until you reach 1. (This is the **Collatz conjecture**: every number anyone has tried eventually reaches 1, but nobody has proved that every number must.)

1. Ask for `n`, print each number on the way to 1, then print how many steps it took.
2. Then use a `for` loop to find which starting number from 1 to 99 takes the **most** steps.

**Expected output**
```
n: 6
6 3 10 5 16 8 4 2 1
Steps: 8
Longest under 100: 97 (118 steps)
```

Hint: `print(n, end=" ")` prints without moving to a new line.

## Check yourself

<details>
<summary>How many times does <code>for i in range(3, 10):</code> run?</summary>

7 times: 3, 4, 5, 6, 7, 8 and 9. That's stop minus start, so 10 − 3 = 7.
</details>

<details>
<summary>Which loop fits "keep asking until the user types quit"?</summary>

A `while` loop. You can't know ahead of time how many times they'll answer.
</details>

## Watch

- **MIT 6.100L** (Ana Bell, MIT OpenCourseWare): [Lecture 3: Iteration](https://www.ocw.mit.edu/courses/6-100l-introduction-to-cs-and-programming-using-python-fall-2022/resources/6100l-lecture-3-multi_mp4/), [Lecture 4: Loops over Strings, Guess-and-Check, and Binary](https://www.ocw.mit.edu/courses/6-100l-introduction-to-cs-and-programming-using-python-fall-2022/resources/6100l-lecture-4-multi_mp4/)
- **Harvard CS50P** (David Malan): [Lecture 2: Loops](https://cs50.harvard.edu/python/weeks/2/)
- **CS50P shorts** (one topic each): [For Loops](https://cs50.harvard.edu/python/shorts/for_loops/), [While Loops](https://cs50.harvard.edu/python/shorts/while_loops/)

## Go deeper

OpenStax, [*Introduction to Python Programming*](https://openstax.org/details/books/introduction-python-programming): §5.1 While loop, §5.2 For loop, §5.4 Break and continue.
