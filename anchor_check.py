import re

def find_distance(line, name):
    match = re.search(name + r"\[.*?\]=([\d.]+)", line)
    if match:
        return float(match.group(1))
    return None

for name in ["830A", "129C", "479C", "448B"]:
    distances = []
    for line in open("walk_2026-12-25_13-11-46.txt"):
        distance = find_distance(line, name)
        if distance:
            distances.append(distance)

    total = 0
    for distance in distances:
        total = total + distance

    print("Readings:", len(distances))
    print(name, "average distance:", total / len(distances))