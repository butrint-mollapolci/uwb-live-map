import re
import matplotlib.pyplot as plt
import serial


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

dot, = plt.plot([], [], "o", color="red", markersize=16)
board = serial.Serial("COM3", 115200)

while True:
    line = board.readline().decode(errors="ignore")
    position = find_position(line)
    if position:
        x, y = position
        dot.set_data([x], [y])
        plt.pause(0.01)