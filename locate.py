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

print("Middle:", misfit(0.5, 1, distances))
print("Corner:", misfit(0, 0, distances))