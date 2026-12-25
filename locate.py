import math
import re
from kalman import kalman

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

def average_jump(xs, ys):
    total = 0
    for i in range(1, len(xs)):
        jump_x = xs[i] - xs[i-1]
        jump_y = ys[i] - ys[i-1]
        total = total + math.sqrt(jump_x ** 2 + jump_y ** 2)
    return total / (len(xs) - 1)
def smooth(values, trust):
    result = [values[0]]
    for i in range(1, len(values)):
        old = result[i - 1]
        new = old + trust * (values[i] - old)
        result.append(new)
    return result
def average_gap(xs1, ys1, xs2, ys2):
    total = 0
    for i in range(len(xs1)):
        gap_x = xs1[i] - xs2[i]
        gap_y = ys1[i] - ys2[i]
        total = total + math.sqrt(gap_x ** 2 + gap_y ** 2)
    return total / len(xs1)
my_xs = []
my_ys = []
skipped = 0
gaps = []
edge = 0
board_xs = []
board_ys = []

for line in open("walk_2026-12-25_14-50-30.txt"):
    distances = []
    for name in ["830A", "129C", "479C", "448B"]:
        distances.append(find_distance(line, name))
    if None in distances or find_position(line) is None:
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
            board_xs.append(board_x)
            board_ys.append(board_y)
            gaps.append(math.sqrt((x - board_x) ** 2 + (y - board_y) ** 2))

print("Located:", len(my_xs))
print("Skipped:", skipped)
print("x goes from", min(my_xs), "to", max(my_xs))
print("Average gap in cm:", sum(gaps) / len(gaps) * 100)
print("Stuck on the edge:", edge, "out of", len(my_xs))
print("My jump in cm:", average_jump(my_xs, my_ys) * 100)
print("Board jump in cm:", average_jump(board_xs, board_ys) * 100)
for trust in [1, 0.5, 0.3, 0.1]:
    smooth_xs = smooth(my_xs, trust)
    smooth_ys = smooth(my_ys, trust)
    jump = average_jump(smooth_xs, smooth_ys) * 100
    gap = average_gap(smooth_xs, smooth_ys, board_xs, board_ys) * 100
    print("trust", trust, "jump", jump, "gap", gap)
kalman_xs = kalman(my_xs, 0.1, 0.01)
kalman_ys = kalman(my_ys, 0.1, 0.01)
print("Kalman jump:", average_jump(kalman_xs, kalman_ys) * 100)
print("Kalman gap:", average_gap(kalman_xs, kalman_ys, board_xs, board_ys) * 100)