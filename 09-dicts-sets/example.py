pr = {"mile": "5:42", "5K": "19:30"}
print(pr["mile"])
pr["10K"] = "41:05"
print(len(pr), "5K" in pr, pr.get("marathon", "none yet"))

for event, time in pr.items():
    print(f"{event}: {time}")

counts = {}
for letter in "banana":
    counts[letter] = counts.get(letter, 0) + 1
print(counts)

a = {"calc", "physics", "cs"}
b = {"cs", "french"}
print(a & b, len(a | b), len(set([1, 1, 2, 3, 3])))
