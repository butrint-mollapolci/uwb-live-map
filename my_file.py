import re

line = "830A[0.00,0.00,0.00]=3.10 est[0.55,2.83,1.02,84]"
match = re.search(r"est\[([-\d.]+),([-\d.]+)", line)

print(match.group(1))
print(match.group(2))