import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from locate import kalman_xs, kalman_ys

xs = kalman_xs[300:420]
ys = kalman_ys[300:420]

plt.figure(figsize=(6, 8))
plt.plot([0, 1, 1, 0], [0, 0, 2, 2], "s", color="black", markersize=12)
plt.xlim(-1, 2)
plt.ylim(-1, 3)
plt.gca().set_aspect("equal")
plt.fill([0, 1, 1, 0], [0, 0, 0.7, 0.7], color="red", alpha=0.2)
trail, = plt.plot([], [], "-", color="blue", alpha=0.4)
dot, = plt.plot([], [], "o", color="green", markersize=16)

def draw(i):
    start = max(0, i - 50)
    trail.set_data(xs[start:i + 1], ys[start:i + 1])
    dot.set_data([xs[i]], [ys[i]])
    if 0 < xs[i] < 1 and 0 < ys[i] < 0.7:
        dot.set_color("red")
        plt.title("DANGER")
    else:
        dot.set_color("green")
        plt.title("Safe")

movie = FuncAnimation(plt.gcf(), draw, frames=len(xs))
movie.save("replay.gif", writer="pillow", fps=10)