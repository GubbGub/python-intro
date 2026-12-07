# Lesson 8 exercise: three small tools
# Fill in each function so it RETURNS the answer. Then run this file.
# The tests at the bottom print "All tests passed!" when everything works.


def c_to_f(c):
    """Convert Celsius to Fahrenheit: F = C * 9/5 + 32."""
    pass  # replace this line


def is_even(n):
    """Return True if n is even, otherwise False."""
    pass  # replace this line


def mile_pace(minutes, miles):
    """Return the pace per mile as a "m:ss" string, e.g. mile_pace(25.5, 3) -> "8:30"."""
    pass  # replace this line


# ---- tests (don't edit below this line) ----
assert c_to_f(0) == 32, "c_to_f(0) should be 32"
assert c_to_f(100) == 212, "c_to_f(100) should be 212"
assert c_to_f(-40) == -40, "c_to_f(-40) should be -40"
assert is_even(4) is True, "is_even(4) should be True"
assert is_even(7) is False, "is_even(7) should be False"
assert mile_pace(25.5, 3) == "8:30", "mile_pace(25.5, 3) should be '8:30'"
assert mile_pace(21, 3) == "7:00", "mile_pace(21, 3) should be '7:00'"
assert mile_pace(6.25, 1) == "6:15", "mile_pace(6.25, 1) should be '6:15'"
print("All tests passed!")
