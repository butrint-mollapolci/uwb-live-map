import re
import matplotlib.pyplot as plt
import serial
from datetime import datetime
import time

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

zone_left = 0
zone_right = 1
zone_bottom = 0
zone_top = 0.7

plt.fill([zone_left, zone_right, zone_right, zone_left],
         [zone_bottom, zone_bottom, zone_top, zone_top],
         color="red", alpha=0.2)
trail_x = []
trail_y = []
trail, = plt.plot([], [], "-", color="blue", alpha=0.4)
dot, = plt.plot([], [], "o", color="red", markersize=16)
board = serial.Serial("COM3", 115200)

filename = datetime.now().strftime("walk_%Y-%m-%d_%H-%M-%S.txt")
log = open(filename, "w")
print("Saving to", filename)
while True:
    line = board.readline().decode(errors="ignore")
    log.write(str(time.time()) + " " + line.strip() + "\n")
    log.flush()
    position = find_position(line)
    if position:
        x, y = position
        dot.set_data([x], [y])
        trail_x.append(x)
        trail_y.append(y)
        trail.set_data(trail_x[-50:], trail_y[-50:])
        if zone_left < x < zone_right and zone_bottom < y < zone_top:
            dot.set_color("red")
            plt.title("DANGER")
        else:
            dot.set_color("green")
            plt.title("Safe")
        plt.pause(0.01)