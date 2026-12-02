program = open("input.txt").read()

order = "roygbv"
to_find = ["r", "v", "b", "g", "y", "o"]
program = [x for x in program]

new_program = []
while program and to_find:
    find = to_find.pop(0)
    for x in program:
        if x == find:
            new_program.append(x)
    if find in program:
        program.remove(find)
program = ''.join(new_program)

curr = "r"
index = 0
distance = 0
for instruction in program:
    while True:
        index += 1
        distance += 1
        if index == len(order):
            index = 0
        if order[index] == instruction:
            break
print(distance)
