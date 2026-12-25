import re


def find_position(line):
    match = re.search(r"est\[([-\d.]+),([-\d.]+)", line)
    if match:
        x = float(match.group(1))
        y = float(match.group(2))
        return x, y
    return None


xs = []
ys = []
for line in open("loggerfor4v1.txt"):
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