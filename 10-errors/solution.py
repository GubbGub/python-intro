def get_int(prompt, low, high):
    """Ask until the user types a whole number from low to high, then return it."""
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("That's not a whole number. Try again.")
            continue
        if low <= value <= high:
            return value
        print(f"Enter a number from {low} to {high}.")


miles = get_int("Miles (1-100): ", 1, 100)
print(f"Got it: {miles} miles.")
