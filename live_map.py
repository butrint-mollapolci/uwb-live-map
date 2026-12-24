import re

def find_position(line):
    match = re.search(r"est\[([-\d.]+),([-\d.]+)", line)
    if match:
        x = float(match.group(1))
        y = float(match.group(2))
        return x, y
    return None

print(find_position("830A[0.00,0.00,0.00]=3.10 est[0.55,2.83,1.02,84]"))
print(find_position("479C[1.00,2.00,0.00]=1.54 830A[0.00,0.00,0.00]=3.09"))