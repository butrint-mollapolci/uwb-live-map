import re

def find_distance(line, name):
    match = re.search(name + r"\[.*?\]=([\d.]+)", line)
    if match:
        return float(match.group(1))
    return None

distances = []
for line in open("walk_2026-12-25_13-11-46.txt"):
    distance = find_distance(line, "830A")
    if distance:
        distances.append(distance)

total = 0
for distance in distances:
    total = total + distance

print("Readings:", len(distances))
print("A2 average distance:", total / len(distances))