from collections import defaultdict

data = defaultdict(int)

puzzle = open("input.txt").read()

puzzle = puzzle.splitlines()

for id in puzzle:
    data[id] += 1

ids = []
counts = []

for key, value in data.items():
    ids.append(key)
    counts.append(value)

ids = [id for _, id in sorted(zip(counts, ids))]

print(int(ids[-1]) * int(ids[-2]) * int(ids[-3]))
print(int(ids[0]) * int(ids[1]) * int(ids[2]))
