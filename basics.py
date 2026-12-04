r = 255
g = 165
b = 0
print(f"rgb({r}, {g}, {b})")

name = "orange"
print(f"{name} is rgb({r}, {g}, {b})")

total = r + g + b
print(total)

if total > 600:
    print("light")
    print("Use dark text on this color.")
elif total > 300:
    print("medium")
else:
    print("dark")

def brightness(r, g, b):
    """Return the three channels added together."""
    return r + g + b

def to_css(r, g, b):
    """Return the color as a CSS rgb() string."""
    return f"rgb({r}, {g}, {b})"

print(brightness(255, 165, 0))
print(to_css(255, 165, 0))
print(to_css(0, 128, 128))

def describe(r, g, b):
    """Return light, medium, or dark for a color."""
    total = brightness(r, g, b)
    if total > 600:
        return "light"
    elif total > 300:
        return "medium"
    else:
        return "dark"

print(describe(255, 255, 255))
print(describe(255, 165, 0))
print(describe(0, 0, 128))

def describe_point(x, y):
    """Describe where a point is located."""
    if x == 0 and y == 0:
        return "origin"
    if x == 0 or y == 0:
        return "on an axis"
    if x > 0 and y > 0:
        return "Q1"
    if x < 0 and y > 0:
        return "Q2"
    if x < 0 and y < 0:
        return "Q3"
    return "Q4"

print(describe_point(0, 0))
print(describe_point(0, 3))
print(describe_point(2, 3))
print(describe_point(-2, 3))
print(describe_point(-2, -3))
print(describe_point(2, -3))