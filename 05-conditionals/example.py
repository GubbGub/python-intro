temp = 78

if temp >= 85:
    print("Hot. Run early.")
elif temp >= 65:
    print("Nice running weather.")
else:
    print("Bring a jacket.")

age = 17
has_permit = True

if age >= 16 and has_permit:
    print("You can drive with a licensed adult.")

if not has_permit:
    print("Get a permit first.")

if 0 <= age <= 120:          # chained comparison
    print("That's a valid age.")
