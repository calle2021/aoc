import re

puzzle = open("input.txt").read()
counter = 0
method = 0
curr = 50
for line in puzzle.splitlines():
    matches = re.findall(r"([A-Za-z])(\d+)", line)[0]
    print(matches[0], matches[1])
    sign = -1 if line[0] == "L"  else 1
    for _ in range(int(line[1:])):
        curr += sign
        if curr > 99:
            curr = 0
        if curr < 0:
            curr = 99
        if curr == 0:
            method += 1
    if curr == 0:
            counter += 1
print(counter, method)