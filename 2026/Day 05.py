from itertools import combinations_with_replacement
from functools import cache

file = open(r"2026/Inputs/Day 05 Input.txt", "r")

buttons = file.read().split(' ')

@cache
def press(val, cmd):
    if cmd[2] == ']':
        return val*10 + int(cmd[1])
    elif cmd[1] == '*':
        return val * int(cmd[2])
    elif cmd[1] == '/':
        return val // int(cmd[2])
    elif cmd[1] == 'o':
        return int(oct(val)[2:])
    elif cmd[1] == 'b':
        return val // 10
    elif cmd[2] == '-':
        return sum([int(cmd[4]) * (10 ** i) if d == cmd[1] else int(d) * (10 ** i) for i, d in enumerate(str(val)[::-1])])

values = set([0])
seen = set()
total = 0
step_values = []

while True:
    values = set(filter(lambda v: len(str(v)) <= 4, set(sum([[press(val, cmd) for cmd in buttons] for val in values], [])) ^ seen))
    seen |= values
    step_values.append(sum(seen))

    if len(step_values) == 3:
        print("Part 1: ", step_values[-1])

    if len(step_values) > 1 and step_values[-1] == step_values[-2]:
        print("Part 2: ", step_values[-1])
        break

    
