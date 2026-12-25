import re
import math

def find_position(line):
    match = re.search(r"est\[([-\d.]+),([-\d.]+)", line)
    if match:
        x = float(match.group(1))
        y = float(match.group(2))
        return x, y
    return None


xs = []
ys = []
for line in open("walk_2026-12-25_13-11-46.txt"):
    position = find_position(line)
    if position:
        x, y = position
        xs.append(x)
        ys.append(y)

total_x = 0
for x in xs:
    total_x = total_x + x
total_y = 0
for y in ys:
    total_y = total_y + y

print("Readings:", len(xs))
print("Average x:", total_x / len(xs))
print("Average y:", total_y / len(ys))

true_x = 0.75
true_y = 1.40
average_x = total_x / len(xs)
average_y = total_y / len(ys)

off_x = average_x - true_x
off_y = average_y - true_y

error = math.sqrt(off_x ** 2 + off_y ** 2)
print("error in cm:", error * 100)

total_off = 0
for x,y in zip(xs, ys):
    off_x = x - average_x
    off_y = y - average_y
    total_off = total_off + math.sqrt(off_x ** 2 + off_y ** 2)
print("jitter in cm", total_off / len(xs) * 100)