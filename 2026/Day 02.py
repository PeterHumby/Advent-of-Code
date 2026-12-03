from functools import cache

file = open(r"2026/Inputs/Day 02 Input.txt", "r")

program = list(file.read())
col_map = {c: i for i, c in enumerate('roygbv')} # Index mapping of colour letters

def d(c1, c2):
    if c1 == c2:
        return len(col_map)
    else:
        return (col_map[c2] - col_map[c1]) % len(col_map)

dist_map = {(c1, c2): d(c1, c2) for c1 in col_map for c2 in col_map}

def process(program):
    p, dist = 'r', 0 # Current colour, total distance travelled

    for inst in program:
        dist += d(p, inst)
        p = inst

    return dist

print("Part 1: ", process(program))

i, col = 0, 'r'
while i < len(program):
    program = program[:i] + sorted(program[i:], key=lambda c: d(col, c), reverse=True)
    col = program[i]
    i += 1
    
print("Part 2: ", process(program))
