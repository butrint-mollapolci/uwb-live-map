import re

def find_distance(line, name):
    match = re.search(name + r"\[.*?\]=([\d.]+)", line)
    if match:
        return float(match.group(1))
    return None

line = "448B[0.00,2.00,0.00]=1.78 830A[0.00,0.00,0.00]=3.63 est[1.21,2.53,1.18,83]"
print(find_distance(line, "830A"))
print(find_distance(line, "448B"))