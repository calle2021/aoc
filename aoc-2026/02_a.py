program = open("input.txt").read()

order = "roygbv"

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
