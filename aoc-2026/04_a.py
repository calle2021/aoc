import itertools
puzzle = open("input.txt").read()

colors = ["r", "o", "y", "g", "b", "v"]
result = 0
for row in puzzle.splitlines():
    instructions = len(row)
    min_instructions = -1
    for i in range(instructions):
        done = False
        combs = [''.join(x) for x in itertools.product(colors, repeat=i+1)]
        combs = combs + [c[::-1] for c in combs]
        for comb in combs:
            pattern = ''.join([comb[j % len(comb)] for j in range(len(row))])
            equal = [pattern[x] == row[x] or row[x] == "?" for x in range(len(pattern))]
            if all(equal):
                min_instructions = i + 1
                done = True
                break
        if done:
            break
    result += min_instructions
print(result)