# Lesson 11 · Files & modules

**Time:** ~35 minutes

## The idea

When a program ends, its variables are gone. **Files** let your data outlive the program. **Modules** let your code outlive one file: you write a function once and import it anywhere.

> Run this lesson's files from **inside** the lesson folder (`cd 11-files-modules`, then `python example.py`). File names like `"notes.txt"` are found relative to the folder your terminal is in.

### 1. Writing a file

```py
with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("Loops repeat code.\n")      # write() doesn't add a new line for you
    f.write("Functions return values.\n")
```

- `"w"` **writes** a new file and **erases** whatever was already in it.
- `"a"` **appends** to the end and keeps what's already there.
- `"r"` **reads**. It's the default if you leave the mode out.
- `with` closes the file for you when the block ends, even if an error happens. Always use it.

### 2. Reading a file

```py
with open("notes.txt", encoding="utf-8") as f:
    for line in f:                      # one line at a time
        print(line.strip())             # strip() removes the trailing "\n"
```

Everything you read from a file is a **string**, just like `input()`. To do math with it, convert it with `int()` or `float()`.

### 3. Your own modules

Any `.py` file is a module. This folder has one called `greetings.py`:

```py
# greetings.py
def hello(name):
    return f"Hello, {name}!"

if __name__ == "__main__":
    print(hello("tester"))   # only runs when you run greetings.py directly
```

Any file in the same folder can use it:

```py
from greetings import hello
print(hello("Ada"))
```

**What's `if __name__ == "__main__":` for?** Python sets `__name__` to `"__main__"` only for the file you actually ran. So that block is a good place for quick tests, and it **won't** run when another file imports the module.

## Exercise: save, load, and reuse

1. Make a new file in this folder called `mytools.py` with a function `mean(numbers)` that returns the average of a list.
2. In `exercise.py`, write the runs `[3.1, 5.0, 6.2, 4.5, 8.0, 3.1]` to `runs.txt`, one per line.
3. Read `runs.txt` back into a **new** list of floats.
4. Import `mean` from your module and print how many runs you read and their mean, rounded to 2 decimals.

**Expected output**
```
Read 6 runs from runs.txt
Mean: 4.98 mi
```

(The finished version is split across `solution.py` and `solution_tools.py`.)

## Check yourself

<details>
<summary>You open a file with <code>"w"</code> to add one line. What happens to what was already in it?</summary>

It's erased. `"w"` starts the file from scratch. Use `"a"` to add to the end.
</details>

<details>
<summary>Why does <code>sum(lines)</code> fail on lines you just read from a file?</summary>

They're strings like `"3.1\n"`. Convert each one first: `float(line)`. `float()` ignores the surrounding whitespace for you.
</details>

## Watch

- **Harvard CS50P** (David Malan): [Lecture 6: File I/O](https://cs50.harvard.edu/python/weeks/6/), [Lecture 4: Libraries](https://cs50.harvard.edu/python/weeks/4/)
- **CS50P shorts** (one topic each): [Reading and Writing Files](https://cs50.harvard.edu/python/shorts/reading_writing_files/), [Creating Modules and Packages](https://cs50.harvard.edu/python/shorts/creating_modules_packages/)

## Go deeper

OpenStax, [*Introduction to Python Programming*](https://openstax.org/details/books/introduction-python-programming): §7.1 Module basics, §7.2 Importing names, §7.3 Top-level code, §14.1 Reading from files, §14.2 Writing to files.
