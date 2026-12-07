# Lesson 10 exercise: bulletproof input
# Write get_int(prompt, low, high): keep asking until the user types a whole
# number from low to high (inclusive), then return it.
#
# Expected run (user types abc, then 0, then 3):
#   Miles (1-100): abc
#   That's not a whole number. Try again.
#   Miles (1-100): 0
#   Enter a number from 1 to 100.
#   Miles (1-100): 3
#   Got it: 3 miles.


def get_int(prompt, low, high):
    pass  # replace this line


miles = get_int("Miles (1-100): ", 1, 100)
print(f"Got it: {miles} miles.")
