# Lesson 12 · Final project: Study Log

**Time:** ~150 minutes (spread it over a few sittings)

## The idea

You'll build a real program that remembers things between runs: a **study log**. You tell it what you studied and for how long. It saves every session to a file and shows you a summary of where your time went.

It uses something from every lesson: input and f-strings, conversions, conditionals, loops, lists and tuples, functions, dictionaries, error handling, files and `if __name__ == "__main__":`.

### What it should do

```
Study Log: 0 sessions loaded

1) Add a session   2) Show summary   3) Quit
> 1
Subject: calculus
Minutes (1-600): 90
  Saved: Calculus, 1h 30m

1) Add a session   2) Show summary   3) Quit
> 1
Subject: physics
Minutes (1-600): forty
  That's not a whole number.
Minutes (1-600): 45
  Saved: Physics, 0h 45m

1) Add a session   2) Show summary   3) Quit
> 1
Subject: calculus
Minutes (1-600): 35
  Saved: Calculus, 0h 35m

1) Add a session   2) Show summary   3) Quit
> 2

3 sessions, 2h 50m total
  Calculus    2h 05m
  Physics     0h 45m
Longest session: Calculus, 1h 30m

1) Add a session   2) Show summary   3) Quit
> 3
See you next session.
```

Run it again and it says `3 sessions loaded`. Your data survived.

### How the data is stored

One session per line in `study_log.csv`, as `subject,minutes`:

```
Calculus,90
Physics,45
Calculus,35
```

## Build it in milestones

`exercise.py` has every function already named and described. Fill them in one at a time, and **run the program after each milestone** so you're never debugging everything at once.

| # | Milestone | Uses | Time |
|---|---|---|---|
| 1 | `format_minutes(125)` returns `"2h 05m"` | Lessons 3, 8 | ~10 min |
| 2 | The menu loop in `main()`: 1 / 2 / 3, and anything else prints `Type 1, 2 or 3.` | Lessons 5, 6 | ~20 min |
| 3 | `get_int()` keeps asking until it gets a valid number | Lesson 10 | ~15 min |
| 4 | `add_session()` asks for a subject and minutes and adds a `(subject, minutes)` tuple to the list | Lessons 2, 7 | ~20 min |
| 5 | `totals_by_subject()` and `show_summary()` | Lessons 6, 9 | ~35 min |
| 6 | `save_session()` and `load_sessions()`, so the log survives restarts | Lessons 10, 11 | ~35 min |
| 7 | Edge cases: an empty summary, a blank subject, a missing file | all | ~15 min |

Tips:

- `f"{subject:<12}"` pads text to 12 characters wide, which lines the summary up in columns.
- `line.rsplit(",", 1)` splits on the **last** comma only.
- `load_sessions()` must not crash on the very first run, when the file doesn't exist yet. Which error from Lesson 10 will that raise?

## Stretch goals

Done early? Pick one:

- **Undo:** a menu option that removes the last session. That means rewriting the whole file with `"w"`.
- **Dates:** `from datetime import date`, store `date.today()` with each session, and show this week's total.
- **Weekly goal:** ask for a goal in hours and show a text progress bar like `[######----] 60%`.
- **Top subject:** print which subject you've spent the most time on this week.

## Check yourself

<details>
<summary>Why store each session as a tuple instead of a list?</summary>

A finished session shouldn't change, and a tuple can't be changed by accident. The list of sessions *does* grow, so that one is a list.
</details>

<details>
<summary>Why append with <code>"a"</code> instead of rewriting the whole file each time?</summary>

Appending only adds the new line, so it's faster, and you can't lose old sessions if the program crashes halfway through a write.
</details>

## Watch

- **Harvard CS50P** (David Malan): [Lecture 6: File I/O](https://cs50.harvard.edu/python/weeks/6/)
- **CS50P shorts** (one topic each): [Reading and Writing CSVs](https://cs50.harvard.edu/python/shorts/reading_and_writing_csvs/)

**Where to go next.** Finished the course? Keep going with CS50P's later lectures ([Unit Tests](https://cs50.harvard.edu/python/weeks/5/), [Regular Expressions](https://cs50.harvard.edu/python/weeks/7/), [Object-Oriented Programming](https://cs50.harvard.edu/python/weeks/8/)), then MIT 6.100L lectures 15–26: recursion, classes, and how to measure how fast a program is. Start with [Lecture 15: Recursion](https://www.ocw.mit.edu/courses/6-100l-introduction-to-cs-and-programming-using-python-fall-2022/resources/6100l-lecture-15-version-2_mp4/).

## Go deeper

OpenStax, [*Introduction to Python Programming*](https://openstax.org/details/books/introduction-python-programming): §14.3 Files in different locations and working with CSV files, §10.4 Conditionals and looping in dictionaries, §6.5 Return values.
