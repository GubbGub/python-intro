runs = [3.1, 5.0, 6.2, 4.5, 8.0, 3.1]

total = round(sum(runs), 2)     # round() hides tiny float errors like 29.900000000000002
print(f"Total: {total} mi")
print(f"Average: {round(sum(runs) / len(runs), 2)} mi")
print(f"Longest: {max(runs)} mi")
print(f"Sorted: {sorted(runs)}")

long_runs = 0
for miles in runs:
    if miles > 5:
        long_runs += 1
print(f"Runs over 5 mi: {long_runs}")
