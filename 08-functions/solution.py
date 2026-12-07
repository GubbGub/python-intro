def c_to_f(c):
    """Convert Celsius to Fahrenheit: F = C * 9/5 + 32."""
    return c * 9 / 5 + 32


def is_even(n):
    """Return True if n is even, otherwise False."""
    return n % 2 == 0        # the comparison itself is already True or False


def mile_pace(minutes, miles):
    """Return the pace per mile as a "m:ss" string, e.g. mile_pace(25.5, 3) -> "8:30"."""
    total_seconds = round(minutes / miles * 60)
    return f"{total_seconds // 60}:{total_seconds % 60:02d}"


# ---- tests ----
assert c_to_f(0) == 32, "c_to_f(0) should be 32"
assert c_to_f(100) == 212, "c_to_f(100) should be 212"
assert c_to_f(-40) == -40, "c_to_f(-40) should be -40"
assert is_even(4) is True, "is_even(4) should be True"
assert is_even(7) is False, "is_even(7) should be False"
assert mile_pace(25.5, 3) == "8:30", "mile_pace(25.5, 3) should be '8:30'"
assert mile_pace(21, 3) == "7:00", "mile_pace(21, 3) should be '7:00'"
assert mile_pace(6.25, 1) == "6:15", "mile_pace(6.25, 1) should be '6:15'"
print("All tests passed!")
