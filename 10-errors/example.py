text = input("Miles: ")
try:
    miles = float(text)
    print(f"Pace: {24 / miles:.1f} min/mi")
except ValueError:
    print("That's not a number.")
except ZeroDivisionError:
    print("Miles can't be zero.")

while True:
    try:
        age = int(input("Age: "))
        break
    except ValueError:
        print("Please type a whole number.")
print(f"Age: {age}")
