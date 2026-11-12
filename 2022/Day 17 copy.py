from functools import cache

file = open(r"2022/Inputs/Day 17 Input.txt", "r")
jets = file.read().strip()

shapes = [
    {2 + 4j, 3 + 4j, 4 + 4j, 5 + 4j},
    {3 + 4j, 2 + 5j, 3 + 5j, 4 + 5j, 3 + 6j},
    {2 + 4j, 3 + 4j, 4 + 4j, 4 + 5j, 4 + 6j},
    {2 + 4j, 2 + 5j, 2 + 6j, 2 + 7j},
    {2 + 4j, 2 + 5j, 3 + 4j, 3 + 5j}]

height = 0 # Current height of the tower
height_map = tuple([0, 0, 0, 0, 0, 0, 0])

'''
Inputs:
    - j = Starting index in the jet pattern;
    - s = Index of the shape being dropped;
    - height_map = Tuple of heights in each position relative to the highest point, i.e. (0, -1, -2, -3, -4, -5, -6)

Outputs: Next jet index, Height increase, New height map
'''

@cache
def drop(j, s, height_map):
    shape = shapes[s].copy()
    floor = set([x + y*1j for x,y in enumerate(height_map)]) # Current collision boundary
    walls = set(sum([[-1 + i*1j, 7 + i*1j] for i in range(min(height_map), 8)], []))
    while shape.isdisjoint(floor) and max([z.imag for z in shape]) >= min(height_map):
        modified_shape = set([z + {'>': 1, '<': -1}[jets[j]] for z in shape])
        if modified_shape.isdisjoint(floor) and modified_shape.isdisjoint(walls):
            shape = modified_shape
        shape = set([z - 1j for z in shape])
        j += 1
        j %= len(jets)

    height_map = list(height_map)
    for z in shape:
        x, y = int(z.real), int(z.imag) + 1
        if height_map[x] < y:
            height_map[x] = y
    
    return j, max(height_map), tuple([h - max(height_map) for h in height_map])

j, s, height_map = 0, 0, tuple([0,0,0,0,0,0,0])
# j, s, height_map = 23, 3, tuple([-10, -9, -2, -2, 0, -2, -3])

last_seen = {} # What was the height of the tower when this setup was last seen?

for _ in range(2022):
    j, h, height_map = drop(j, s, height_map)
    height += h
    s += 1
    s %= len(shapes)
