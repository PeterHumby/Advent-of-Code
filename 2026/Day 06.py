from copy import deepcopy

file = open(r"2026/Inputs/Day 06 Input.txt", "r")

edges = {}
vertices = set()

# Generate graph
for line in file.read().split('\n'):
    src, cons = line.split('-')
    cons = set(int(n) for n in cons.split(','))
    edges[int(src)] = edges.get(int(src), set()) | cons
    vertices.add(int(src))
    for c in cons:
        edges[c] = edges.get(c, set()) | set([int(src)])
        vertices.add(c)

# Flood fill from a defined corner to generate a grid from the grid
def gen_grid(c):
    coords = {c: 0, list(edges[c])[0]: 1, list(edges[c])[1]: 1j} # Complex coordinates of each light relative to a random starting corner and its adjacents
    queue = set().union(*[edges[v] - set(coords) for v in edges[c]])

    while len(vertices - set(coords)) > 0:
        for v in queue:
            prev = edges[v].intersection(set(coords))
            if len(prev) == 1:
                z = coords[prev.pop()]
                if z.real > z.imag:
                    coords[v] = z + 1
                else:
                    coords[v] = z + 1j
            else:
                z, w = coords[prev.pop()], coords[prev.pop()]
                coords[v] = max(z.real, w.real) + max(z.imag, w.imag)*1j

        queue = set().union(*[edges[v] - set(coords) for v in queue])

    return coords

def transpose(coords):
    return {c: z.imag + z.real*1j for c, z in coords.items()}

targets = [47+30*1j, 29+59*1j, 56+35*1j]
# targets = [11+20*1j, 10+22*1j, 12+20*1j]

def check_grid(coords):
    offset = coords[1] - targets[0]
    return [targets[0], coords[2] - offset, coords[3] - offset]

coords = {}
for c in set(list(filter(lambda v: len(edges[v]) == 2, vertices))):
    coords = gen_grid(c)
    if check_grid(coords) == targets:
        break
    coords = transpose(coords)

    if check_grid(coords) == targets:
        break
    
grid_lights = {coords[v]: v for v in coords}
w = len(vertices) ** 0.5
print("Part 1: ", grid_lights[(w // 2) + (w // 2)*1j])
print("Part 2: ", coords[2026] - coords[1] + targets[0])