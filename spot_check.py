import re


def find_position(line):
    match = re.search(r"est\[([-\d.]+),([-\d.]+)", line)
    if match:
        x = float(match.group(1))
        y = float(match.group(2))
        return x, y
    return None


xs = []
for line in open("loggerfor4v1.txt"):
    position = find_position(line)
    if position:
        x, y = position
        xs.append(x)

total = 0
for x in xs:
    total = total + x

print("Readings:", len(xs))
print("Average x:", total / len(xs))