import math
import re


def find_time(line):
    first = line.split()[0]
    return float(first)

def find_position(line):
    match = re.search(r"est\[([-\d.]+),([-\d.]+)", line)
    if match:
        x = float(match.group(1))
        y = float(match.group(2))
        return x, y
    return None

times = []
xs = []
ys = []
for line in open("walk_2026-12-25_14-00-14.txt"):
    position = find_position(line)
    if position:
        x, y = position
        times.append(find_time(line))
        xs.append(x)
        ys.append(y)

time1, x1, y1 = times[0], xs[0], ys[0]
time2, x2, y2 = times[1], xs[1], ys[1]

moved = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
took = time2 - time1
speed = moved / took

print("Moved in cm:", moved * 100)
print("Took in seconds:", took)
print("Speed in m/s:", speed)