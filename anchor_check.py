import re
import math


def find_distance(line, name):
    match = re.search(name + r"\[.*?\]=([\d.]+)", line)
    if match:
        return float(match.group(1))
    return None

true_x = 0.50
true_y = 1.00

for name, ax, ay in [("830A", 0, 0), ("129C", 1, 0), ("479C", 1, 2), ("448B", 0, 2)]:
    distances = []
    for line in open("walk_2026-12-25_12-48-13.txt"):
        distance = find_distance(line, name)
        if distance:
            distances.append(distance)

    total = 0
    for distance in distances:
        total = total + distance

    average = total / len(distances)
    should_be = math.sqrt((true_x - ax) ** 2 + (true_y - ay) ** 2)
    off_by = average - should_be
    print(name, "off by", off_by * 100, "cm")