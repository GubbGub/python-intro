# Run from inside this folder:  cd 11-files-modules  then  python solution.py
from solution_tools import mean

runs = [3.1, 5.0, 6.2, 4.5, 8.0, 3.1]

with open("runs.txt", "w", encoding="utf-8") as f:
    for miles in runs:
        f.write(f"{miles}\n")

loaded = []
with open("runs.txt", encoding="utf-8") as f:
    for line in f:
        loaded.append(float(line))

print(f"Read {len(loaded)} runs from runs.txt")
print(f"Mean: {round(mean(loaded), 2)} mi")
