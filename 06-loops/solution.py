# Part 1
n = int(input("n: "))
steps = 0
print(n, end=" ")
while n != 1:
    if n % 2 == 0:
        n = n // 2          # // keeps it a whole number
    else:
        n = 3 * n + 1
    steps += 1
    print(n, end=" ")
print()                     # finish the line
print(f"Steps: {steps}")

# Part 2
best_start, best_steps = 1, 0
for start in range(1, 100):
    n, count = start, 0
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        count += 1
    if count > best_steps:
        best_start, best_steps = start, count
print(f"Longest under 100: {best_start} ({best_steps} steps)")
