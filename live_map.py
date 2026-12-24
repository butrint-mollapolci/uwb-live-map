import re
import matplotlib.pyplot as plt


def find_position(line):
    match = re.search(r"est\[([-\d.]+),([-\d.]+)", line)
    if match:
        x = float(match.group(1))
        y = float(match.group(2))
        return x, y
    return None

plt.plot([0, 1, 1, 0], [0, 0, 2, 2], "s", color="black", markersize=12)
plt.xlim(-1, 2)
plt.ylim(-1, 3)
plt.gca().set_aspect("equal")
plt.show()