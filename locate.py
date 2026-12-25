import math

anchors = [(0, 0), (1, 0), (1, 2), (0, 2)]
line = "448B[0.00,2.00,0.00]=0.33 479C[1.00,2.00,0.00]=1.04 830A[0.00,0.00,0.00]=1.55 129C[1.00,0.00,0.00]=1.74"

def find_distance(line, name):
    for piece in line.split():
        if piece.startswith(name):
            return float(piece.split("=")[1])
    return None

distances = []
for name in ["830A", "129C", "479C", "448B"]:
    distances.append(find_distance(line, name))
print(distances)

def misfit(x, y, distances):
    total = 0
    for anchor, measured in zip(anchors, distances):
        ax, ay = anchor
        should_be = math.sqrt((x - ax) ** 2 + (y - ay) ** 2)
        total = total + (should_be - measured) ** 2
    return total

def locate(distances):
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
    return best_x, best_y

print("Real line:", locate(distances))
print("Secret spot:", locate([0.583, 0.860, 1.655, 1.530]))