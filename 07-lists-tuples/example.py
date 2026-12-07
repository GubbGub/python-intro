runs = [3.1, 5.0, 6.2]
print(runs[0], runs[-1], runs[0:2], len(runs), 5.0 in runs)

runs.append(4.5)
runs.insert(0, 2.0)
runs.remove(5.0)
last = runs.pop()
runs[0] = 2.5
print(runs, "popped:", last)

print(sorted(runs))
runs.sort()
print(sum(runs), max(runs), min(runs))

for miles in runs:
    print(f"{miles} mi")

a = [1, 2, 3]
b = a
b.append(4)
print(a)          # [1, 2, 3, 4] because a and b are the same list

point = (3, 4)
x, y = point
print(x, y)
