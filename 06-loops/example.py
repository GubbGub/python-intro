for letter in "run":
    print(letter)

for i in range(2, 11, 2):
    print(i)

# accumulator
total = 0
for n in range(1, 101):
    total += n
print(total)               # 5050

# while
countdown = 3
while countdown > 0:
    print(countdown)
    countdown -= 1
print("Go!")

# break and continue
for n in range(1, 10):
    if n % 2 == 0:
        continue
    if n > 7:
        break
    print(n)
