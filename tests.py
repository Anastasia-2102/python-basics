def clamp(n):
    """Return n kept between 0 and 255."""
    if n < 0:
        return 0
    elif n > 255:
        return 255
    else:
        return n


def invert(color):
    """Return the opposite color: each channel taken away from 255."""
    inverted = []
    for channel in color:
        inverted.append(255 - channel)
    return inverted

assert clamp(300) == 255
assert clamp(-10) == 0
assert clamp(100) == 100

assert invert([255, 127, 80]) == [0, 128, 175]

print("All tests passed.")