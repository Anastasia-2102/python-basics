import matplotlib.pyplot as plt


def plot_colors(color_dict, filename):
    """Save a 3D picture of named colors, each dot drawn in its own color."""
    fig = plt.figure()
    ax = fig.add_subplot(projection="3d")
    for name, (r, g, b) in color_dict.items():
        ax.scatter(r, g, b, color=(r / 255, g / 255, b / 255), s=120, edgecolors="black")
        ax.text(r, g, b, f" {name}")
    ax.set_xlabel("Red")
    ax.set_ylabel("Green")
    ax.set_zlabel("Blue")
    ax.set_xlim(0, 255)
    ax.set_ylim(0, 255)
    ax.set_zlim(0, 255)
    ax.view_init(elev=30, azim=45)
    plt.savefig(filename, dpi=150)
    plt.close()