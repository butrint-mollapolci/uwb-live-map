def find_trust(unsure, noise):
    return unsure / (unsure + noise)

print("Both the same:", find_trust(0.1, 0.1))
print("Shaky reading:", find_trust(0.1, 0.9))
print("I'm lost:", find_trust(0.9, 0.1))

def update(old, unsure, reading, noise):
    trust = find_trust(unsure, noise)
    new = old + trust * (reading - old)
    unsure = (1 - trust) * unsure
    return new, unsure

print(update(0.50, 0.1, 0.70, 0.1))