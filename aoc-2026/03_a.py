puzzle = open("input.txt").read()

trees = set()
empty = set()
width = 0
height = 0
for y, line in enumerate(puzzle.split("\n")):
    width = len(line)
    height = max(height, y + 1)
    for x, char in enumerate(line):
        if char == "#":
            trees.add((x, y))
        else:
            empty.add((x, y))
squares = set()
for tree in trees:
    x, y = tree
    for i in range(x, width):
        t = (i, y)
        if t == tree or t not in trees:
            continue
        dist = abs(x - i)
        candidate = set(sorted(tuple({tree, t, (x, y + dist), (x + dist, y + dist)})))
        if len(candidate & trees) == 4:
            squares.add(tuple(candidate))
print(len(squares))