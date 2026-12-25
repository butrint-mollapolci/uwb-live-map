import math

anchors = [(0, 0), (1, 0), (1, 2), (0, 2)]
distances = [1.1, 1.1, 1.1, 1.1]

def misfit(x, y, distances):
    total = 0
    for anchor, measured in zip(anchors, distances):
        ax, ay = anchor
        should_be = math.sqrt((x - ax) ** 2 + (y - ay) ** 2)
        total = total + (should_be - measured) ** 2
    return total

best_score = 999
best_x = 0
best_y = 0

for i in range(0, 101):
    for j in range(0, 201):
        x = i / 100
        y = j / 100
        score = misfit(x, y, distances)
        if score < best_score:
            best_score = score
            best_x = x
            best_y = y

print("Tag is at", best_x, best_y, "score", best_score)