import re
import math


def predict(x1, y1, x2, y2, took, ahead):
    speed_x = (x2 - x1) / took
    speed_y = (y2 - y1) / took

    new_x = x2 + speed_x * ahead
    new_y = y2 + speed_y * ahead

    return new_x, new_y

def find_time(line):
    first = line.split()[0]
    return float(first)

def find_position(line):
    match = re.search(r"est\[([-\d.]+),([-\d.]+)", line)
    if match:
        x = float(match.group(1))
        y = float(match.group(2))
        return x, y
    return None

times = []
xs = []
ys = []
for line in open("walk_2026-12-25_14-50-30.txt"):
    position = find_position(line)
    if position:
        x, y = position
        times.append(find_time(line))
        xs.append(x)
        ys.append(y)
steps = 2
errors = []
stay_errors = []
for i in range(5, len(times) - steps):
    took = times[i] - times[i-5]
    guess_x, guess_y = predict(xs[i-5], ys[i-5], xs[i], ys[i], took, steps/10)

    real_x = xs[i+steps]
    real_y = ys[i+steps]

    off_x = guess_x - real_x
    off_y = guess_y - real_y
    error = math.sqrt(off_x ** 2 + off_y ** 2)
    errors.append(error)
    stay_x =  xs[i] - real_x
    stay_y = ys[i] - real_y
    stay_errors.append(math.sqrt(stay_x ** 2 + stay_y ** 2))

print("Guesses:", len(errors))
print("Average miss in cm:", sum(errors) / len(errors) * 100)
print("Stay put miss in cm:", sum(stay_errors) / len(stay_errors) * 100)