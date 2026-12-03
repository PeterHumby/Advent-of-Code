from functools import cache

file = open(r"2026/Inputs/Day 03 Input.txt", "r")

grid = file.read().split('\n')

w = len(grid)

grid = ''.join(grid)

trees = set([(i % w) + (i // w)*1j for i, c in enumerate(grid) if c == '#'])
squares = {n: [[(n-r)*1j - r, n*(1+1j) - r - r, n + r*1j - r] for r in range(n)] for n in range(1,w + 1)}

def search(z, part=1):
    if part == 1:
        return sum([int(set([z + i, z + i*1j, z + i*(1 + 1j)]).issubset(trees)) for i in range(1, int(min(w - z.real, w - z.imag)))])
    else:
        return sum([sum([int(set([z + dz for dz in sqr]).issubset(trees)) for sqr in squares[i]]) for i in range(1,w)])

print("Part 1: ", sum([search(z, part=1) for z in trees]))

print("Part 2: ", sum([search(z, part=2) for z in trees]))
