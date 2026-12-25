def predict(x1, y1, x2, y2, took, ahead):
    speed_x = (x2 - x1) / took
    speed_y = (y2 - y1) / took

    new_x = x2 + speed_x * ahead
    new_y = y2 + speed_y * ahead

    return new_x, new_y

print(predict(0.40, 0.80, 0.50, 1.00, 0.5, 1))