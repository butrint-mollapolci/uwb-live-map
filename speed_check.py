import math

time1, x1, y1 = 20.0, 0.50, 1.00
time2, x2, y2 = 20.1, 0.56, 1.08

moved = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
took = time2 - time1
speed = moved / took

print("Speed in m/s:", speed)