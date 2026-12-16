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


def darken(color, amount):
    """Return the color with amount taken from every channel."""
    result = []

    for channel in color:
        result.append(channel - amount)
    return result


def dim(color):
    result = []

    for channel in color:
        result.append(channel // 2)

    return result


def first_high_blue(color_dict):
    """Return the first color name whose blue channel is at least 128."""
    for name, color in color_dict.items():
        if color[2] >= 128:
            return name

assert clamp(300) == 255
assert clamp(-10) == 0
assert clamp(100) == 100

assert invert([255, 127, 80]) == [0, 128, 175]

assert dim([100, 200, 50]) == [50, 100, 25]
assert dim([255, 128, 0]) == [127, 64, 0]
assert dim([0, 0, 0]) == [0, 0, 0]

colors1 = {
    "red": (255, 0, 0),
    "blue": (0, 0, 255),
    "teal": (0, 128, 128)
}

assert first_high_blue(colors1) == "blue"

colors2 = {
    "teal": (0, 128, 128),
    "red": (255, 0, 0),
    "blue": (0, 0, 255)
}

assert first_high_blue(colors2) == "teal"
assert darken([200, 100, 50], 50) == [150, 50, 0]
assert darken([255, 255, 255], 55) == [200, 200, 200]

print("All tests passed.")