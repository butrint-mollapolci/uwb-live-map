import math
import re

anchors = [(0, 0), (1, 0), (1, 2), (0, 2)]
height = 1

def find_distance(line, name):
    for piece in line.split():
        if piece.startswith(name):
            return float(piece.split("=")[1])
    return None
def find_position(line):
    match = re.search(r"est\[([-\d.]+),([-\d.]+)", line)
    if match:
        x = float(match.group(1))
        y = float(match.group(2))
        return x, y
    return None
def misfit(x, y, height, distances):
    total = 0
    for anchor, measured in zip(anchors, distances):
        ax, ay = anchor
        should_be = math.sqrt((x - ax) ** 2 + (y - ay) ** 2 + height ** 2)
        total = total + (should_be - measured) ** 2
    return total

def locate(distances):
    best_score = 999
    best_x = 0
    best_y = 0

    for i in range(0, 21):
        for j in range(0, 41):
            for k in range(0, 16):
                x = i / 20
                y = j / 20
                height = k/10
                score = misfit(x, y, height, distances)
                if score < best_score:
                    best_score = score
                    best_x = x
                    best_y = y
    return best_x, best_y


my_xs = []
my_ys = []
skipped = 0
gaps = []
edge = 0

for line in open("walk_2026-12-25_14-50-30.txt"):
    distances = []
    for name in ["830A", "129C", "479C", "448B"]:
        distances.append(find_distance(line, name))
    if None in distances:
        skipped = skipped + 1
    else:
        x, y = locate(distances)
        my_xs.append(x)
        my_ys.append(y)
        if x == 0 or x == 1 or y == 0 or y == 2:
            edge = edge + 1
        board = find_position(line)
        if board:
            board_x, board_y = board
            gaps.append(math.sqrt((x - board_x) ** 2 + (y - board_y) ** 2))

print("Located:", len(my_xs))
print("Skipped:", skipped)
print("x goes from", min(my_xs), "to", max(my_xs))
print("Average gap in cm:", sum(gaps) / len(gaps) * 100)
print("Stuck on the edge:", edge, "out of", len(my_xs))