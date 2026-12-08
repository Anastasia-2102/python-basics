from rich.console import Console

console = Console(highlight=False)

def show(name, color):
    """Print a color's name and channels, in that color."""
    r, g, b = color
    style = f"rgb({r},{g},{b})"
    console.print(f"{name} {color}", style=style)

colors = {
    "red": (255, 0, 0),
    "green": (0, 255, 0),
    "blue": (0, 0, 255),
    "yellow": (255, 255, 0),
    "orange": (255, 165, 0),
    "purple": (128, 0, 128),
    "teal": (0, 128, 128),
    "coral": (255, 127, 80),
    
}