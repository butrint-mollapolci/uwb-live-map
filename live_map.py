import re

def find_position(line):
    match = re.search(r"est\[([-\d.]+),([-\d.]+)", line)
    if match:
        x = float(match.group(1))
        y = float(match.group(2))
        return x, y
    return None

count = 0

for line in open("loggerfor4v1.txt"):
    position = find_position(line)
    if position:
        x, y = position
        print(x, y)
        count = count + 1

print("Positions found:", count)