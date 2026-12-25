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

speeds = []
for i in range(1, len(times)):
    moved = math.sqrt((xs[i] - xs[i-1]) ** 2 + (ys[i] - ys[i-1]) ** 2)
    took = times[i] - times[i - 1]
    speeds.append(moved / took)

print("Average speed:", sum(speeds) / len(speeds))
print("Fastest:", max(speeds))