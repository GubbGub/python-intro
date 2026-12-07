# Lesson 9 · Dictionaries & sets

**Time:** ~35 minutes

## The idea

A list finds things by **position** (`runs[2]`). A **dictionary** finds things by **name**: it maps each **key** to a **value**, like a word to its definition. A **set** is a bag of **unique** values with no order.

### 1. Dictionaries

```py
pr = {"mile": "5:42", "5K": "19:30"}    # key: value pairs in curly braces

print(pr["mile"])                     # 5:42, looked up by key
pr["10K"] = "41:05"                   # add a new key (or replace an existing one)
print(len(pr))                        # 3
print("5K" in pr)                     # True: "in" checks the KEYS
print(pr.get("marathon", "none yet")) # .get() gives a default instead of crashing
```

`pr["marathon"]` would raise a `KeyError` because that key doesn't exist. `.get()` is the safe way to look something up.

### 2. Looping over a dictionary

```py
for event, time in pr.items():        # .items() gives (key, value) pairs
    print(f"{event}: {time}")
```

### 3. The counting pattern

This is probably the most useful thing dictionaries do:

```py
counts = {}
for letter in "banana":
    counts[letter] = counts.get(letter, 0) + 1
print(counts)                         # {'b': 1, 'a': 3, 'n': 2}
```

The first time a letter shows up, `.get(letter, 0)` gives 0, so its count becomes 1. After that, it adds 1 to whatever is already stored.

### 4. Sets

```py
tags = {"python", "math", "python"}   # duplicates disappear
print(tags)                           # {'python', 'math'} (order may vary)

a = {"calc", "physics", "cs"}
b = {"cs", "french"}
print(a & b)                          # {'cs'}: in both (intersection)
print(a | b)                          # all four subjects (union)
print(len(set([1, 1, 2, 3, 3])))      # 3: a quick way to count unique values
```

**Why are `in` checks fast?** Dictionaries and sets jump straight to where a key is stored (this is called *hashing*), so they don't have to scan every item the way a list does. For a million items, that's the difference between one look and a million.

## Exercise: word counter

Count the words in this sentence:

```py
text = "The quick brown fox jumps over the lazy dog. The dog sleeps."
```

1. Make everything lowercase and remove the periods, then split it into words.
2. Count how many times each word appears, using a dictionary.
3. Print the most common word and its count.
4. Use a set to print how many **different** words there are.

**Expected output**
```
Words: 12
Most common: "the" (3 times)
Different words: 9
```

Hint: `max(counts, key=counts.get)` gives the key with the biggest value.

## Check yourself

<details>
<summary>What does <code>{"a": 1, "a": 2}</code> become?</summary>

`{"a": 2}`. Keys are unique, so the second value replaces the first.
</details>

<details>
<summary>When would you pick a list over a set?</summary>

When order matters or duplicates matter, like a log of runs in the order they happened. A set throws away both.
</details>

## Watch

- **MIT 6.100L** (Ana Bell, MIT OpenCourseWare): [Lecture 14: Dictionaries](https://www.ocw.mit.edu/courses/6-100l-introduction-to-cs-and-programming-using-python-fall-2022/resources/6100l-lecture-14-multi_mp4/)
- **Harvard CS50P** (David Malan): [Lecture 2: Loops](https://cs50.harvard.edu/python/weeks/2/)
- **CS50P shorts** (one topic each): [Dictionaries](https://cs50.harvard.edu/python/shorts/dictionaries/), [Dictionary Methods](https://cs50.harvard.edu/python/shorts/dictionary_methods/)

## Go deeper

OpenStax, [*Introduction to Python Programming*](https://openstax.org/details/books/introduction-python-programming): §10.1 Dictionary basics, §10.3 Dictionary operations, §10.4 Conditionals and looping in dictionaries.
