from itertools import product
puzzle = """[9] [*9] [/2] [1->9] [oct] [bksp]"""
#puzzle = open("input.txt").read()
puzzle = puzzle.replace("[", "").replace("]", "")
buttons = puzzle.split(" ")
combinations = []
for press in range(len(buttons)):
    combinations += list(product(buttons, repeat = press + 1))

def to_oct(number):
    oct = ""
    if number > 0:
        oct = oct + to_oct(int(number / 8))
        oct = oct + str(number % 8)
    return oct

def fancy_digit(numbers):
    display = "0"
    prev = display
    for number in numbers:
        if not display:
            continue
        if number == "bksp":
            if display != "0":
                display = display[:-1]
        if number == "oct":
            if display != "0":
                display = to_oct(int(display))
        if number[0] == "*":
            display = str(int(display) * int(number[1]))
        if number[0] == "/":
            display = str(int(display) // int(number[1]))
        if "->" in number:
            a, b = number.split("->")
            display = display.replace(a, b)
        if number.isdigit():
            display = display + number
        if len(number) > 4:
            display = prev
        else:
            prev = display
    print(display)
    return display

numbers = set()
for combination in combinations:
    display = fancy_digit(combination)
    if display:
        numbers.add(int(display))
print(sum(numbers))