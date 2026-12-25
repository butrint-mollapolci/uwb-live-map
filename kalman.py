def find_trust(unsure, noise):
    return unsure / (unsure + noise)


def update(old, unsure, reading, noise):
    trust = find_trust(unsure, noise)
    new = old + trust * (reading - old)
    unsure = (1 - trust) * unsure
    return new, unsure


def kalman(readings, noise, wander):
    place = readings[0]
    unsure = noise
    result = [place]
    for i in range(1, len(readings)):
        unsure = unsure + wander
        place, unsure = update(place, unsure, readings[i], noise)
        result.append(place)
    return result