from rich.console import Console

console = Console(highlight=False)

orange = (255, 165, 0)

print(orange)
print(orange[0])
print(orange[1])
print(len(orange))

for channel in orange:
    print(channel)

def brightness(color):
    """Return the channels of one color added together."""
    total = 0
    for channel in color:
        total = total + channel
    return total

print(brightness(orange))
print(sum(orange))

console.print("orange", style="rgb(255,165,0)")
console.print("teal", style="rgb(0,128,128)")

teal = [0, 128, 128]
purple = [128, 0, 128]

def show(name, color):
    """Print a color's name and channels, in that color."""
    r, g, b = color
    style = f"rgb({r},{g},{b})"
    console.print(f"{name} {color}", style=style)

show("orange", orange)
show("teal", teal)

def dim(color):
    """Return the color at half strength, in whole numbers."""
    dimmed = []
    for channel in color:
        dimmed.append(channel // 2)
    return dimmed

show("dim orange", dim(orange))
show("dim teal", dim(teal))

def lighten(color):
    """Return the color moved halfway to white, in whole numbers."""
    lighter = []
    for channel in color:
        lighter.append((channel + 255) // 2)
    return lighter

show("lighten orange", lighten(orange))
show("lighten teal", lighten(teal))

def invert(color):
    """Return the opposite color: each channel taken away from 255."""
    inverted = []
    for channel in color:
        inverted.append(255 - channel)
    return inverted

show("invert orange", invert(orange))
show("invert teal", invert(teal))

from_ai = [255 - c for c in orange]
print(invert(orange) == from_ai)

def quarter(color):
    """Return each color channel at one-quarter strength."""
    quartered = []
    for channel in color:
        quartered.append((channel  + 128) // 2)
    return quartered

show("quarter orange", quarter(orange))
show("quarter teal", quarter(teal))
show("quarter purple", quarter(purple))