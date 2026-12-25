import math

def find_time(line):
    first = line.split()[0]
    return float(first)

test = "1798228814.86 479C[1.00,2.00,0.00]=0.45 est[0.73,1.50,0.10,85]"
print(find_time(test))

time1, x1, y1 = 20.0, 0.50, 1.00
time2, x2, y2 = 20.1, 0.56, 1.08

moved = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
took = time2 - time1
speed = moved / took

print("Speed in m/s:", speed)