def greet(name):
    print(f"Hello, {name}!")

greet("Ada")
greet("Grace")


def area(width, height):
    return width * height

room = area(12, 10)
print(room + area(3, 4))        # 132


def pace(minutes, miles=1):
    return minutes / miles

print(pace(24, 3), pace(9))


def c_to_f(c):
    """Convert Celsius to Fahrenheit."""
    return c * 9 / 5 + 32

print(c_to_f(100))              # 212.0
