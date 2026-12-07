# Lesson 7 · Lists & tuples

**Time:** ~35 minutes

## The idea

A **list** holds many values in one variable, in order. Everything you learned about indexing and slicing strings works on lists too. The big difference is that **lists can change** (they're *mutable*), and strings can't.

### 1. Making and reading a list

```py
runs = [3.1, 5.0, 6.2]      # square brackets, commas between items

print(runs[0])              # 3.1, the first item
print(runs[-1])             # 6.2, the last item
print(runs[0:2])            # [3.1, 5.0]
print(len(runs))            # 3
print(5.0 in runs)          # True
```

### 2. Changing a list

```py
runs.append(4.5)            # add to the end         -> [3.1, 5.0, 6.2, 4.5]
runs.insert(0, 2.0)         # add at index 0         -> [2.0, 3.1, 5.0, 6.2, 4.5]
runs.remove(5.0)            # remove the first 5.0   -> [2.0, 3.1, 6.2, 4.5]
last = runs.pop()           # remove and return the last item (4.5)
runs[0] = 2.5               # replace an item        -> [2.5, 3.1, 6.2]
```

Unlike string methods, most list methods change the list **in place** and return `None`. So write `runs.sort()`, not `runs = runs.sort()`. That second version leaves you with `None`.

```py
print(sorted(runs))         # a NEW sorted list; runs is unchanged
runs.sort()                 # sorts runs itself
print(sum(runs), max(runs), min(runs))
```

### 3. Looping over a list

```py
for miles in runs:
    print(f"{miles} mi")
```

### 4. The aliasing gotcha

```py
a = [1, 2, 3]
b = a          # b is NOT a copy. It's a second name for the SAME list.
b.append(4)
print(a)       # [1, 2, 3, 4]
c = a.copy()   # this IS a separate copy
```

### 5. Tuples: lists that can't change

```py
point = (3, 4)              # parentheses instead of brackets
x, y = point                # "unpacking" gives each item its own name
# point[0] = 5              -> TypeError: tuples are immutable
```

Use a tuple when the group of values should stay fixed, like coordinates or an RGB color. Use a list when you'll add, remove or change items.

## Exercise: running log

Start with this week's runs, in miles: `[3.1, 5.0, 6.2, 4.5, 8.0, 3.1]`. Print:

1. the total distance
2. the average, rounded to 2 decimals
3. the longest run
4. the runs from shortest to longest, without changing the original list
5. how many runs were longer than 5 miles (use a loop)

**Expected output**
```
Total: 29.9 mi
Average: 4.98 mi
Longest: 8.0 mi
Sorted: [3.1, 3.1, 4.5, 5.0, 6.2, 8.0]
Runs over 5 mi: 2
```

## Check yourself

<details>
<summary>What does <code>nums = [3, 1, 2].sort()</code> store in <code>nums</code>?</summary>

`None`. `.sort()` sorts the list in place and returns nothing. Use `sorted([3, 1, 2])` to get a new sorted list back.
</details>

<details>
<summary>Why does <code>print(round(29.9 / 6, 2))</code> give <code>4.98</code>, not <code>4.983333</code>?</summary>

`round(value, 2)` keeps 2 digits after the decimal point. 29.9 ÷ 6 = 4.98333…, which rounds to 4.98.
</details>

## Watch

- **MIT 6.100L** (Ana Bell, MIT OpenCourseWare): [Lecture 9: Lambda Functions, Tuples, and Lists](https://www.ocw.mit.edu/courses/6-100l-introduction-to-cs-and-programming-using-python-fall-2022/resources/6100l-lecture-9-version-2_mp4/), [Lecture 10: Lists and Mutability](https://www.ocw.mit.edu/courses/6-100l-introduction-to-cs-and-programming-using-python-fall-2022/resources/6100l-lecture-10-version-3_1_mp4/), [Lecture 11: Aliasing and Cloning](https://www.ocw.mit.edu/courses/6-100l-introduction-to-cs-and-programming-using-python-fall-2022/resources/6100l-lecture-11-version-2_mp4/)
- **Harvard CS50P** (David Malan): [Lecture 2: Loops](https://cs50.harvard.edu/python/weeks/2/)
- **CS50P shorts** (one topic each): [Lists](https://cs50.harvard.edu/python/shorts/lists/), [List Methods](https://cs50.harvard.edu/python/shorts/list_methods/), [Tuples](https://cs50.harvard.edu/python/shorts/tuples/)

## Go deeper

OpenStax, [*Introduction to Python Programming*](https://openstax.org/details/books/introduction-python-programming): §3.4 List basics, §3.5 Tuple basics, §9.1 Modifying and iterating lists, §9.2 Sorting and reversing lists.
