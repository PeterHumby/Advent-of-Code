from copy import deepcopy

file = open(r"2026/Inputs/Day 06 Input.txt", "r")

# This is basically a jigsaw, solving it the same way you would approach a jigsaw.

edges = {}

for line in file.read().split('\n'):
    src, cons = line.split('-')
    cons = set(int(n) for n in cons.split(','))
    edges[int(src)] = edges.get(int(src), set()) | cons | set([int(src)])
    for c in cons:
        edges[c] = edges.get(c, set()) | set([int(src)]) | set([c])

def del_vertices(edges, vertices):
    for v in vertices:
        edges.pop(v)

    for v in edges:
        edges[v] = set(filter(lambda u: u not in vertices, edges[v]))

    return edges

def find_border(edges):
    border = set(v for v in edges if len(edges[v]) == 3)  # Find the corners (i.e. vertices connected to 3 edges, 2 connections + itself)
    queue = set().union(*[edges[v] for v in border]) - border
    while len(queue) > 0:
        border |= queue
        queue = set(filter(lambda v: len(edges[v]) <= 4, set().union(*[edges[v] for v in border]) - border))
    return border

def mid_search(edges):

    while len(edges) > 1:
        edges = del_vertices(edges, find_border(edges))

    return list(edges)[0]

print("Part 1: ", mid_search(deepcopy(edges)))

def dfs(p1, p2, edges): # Give the manhattan distance between two specified points p1 and p2 over a set of edges, intended for use with the known coordinate vertices 1,2,3
    seen = set([p1])
    queue = set([p1])
    steps = 0

    while p2 not in seen:
        queue = set().union(*[edges[v] for v in queue]) - seen
        if not queue:
            raise ValueError(f"No path between {p1} and {p2}")
        seen |= queue
        steps += 1

    return steps

coords = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
target = 2026

point_sets = {c: set() for c in coords}
deltas = {c: dfs(c, target, edges) for c in coords}

# for c in coords:

for c in coords:
    for k in range(deltas[c] + 1):
        point_sets[c].add((coords[c][0] + k, coords[c][1] + (deltas[c] - k)))
        point_sets[c].add((coords[c][0] - k, coords[c][1] + (deltas[c] - k)))

        point_sets[c].add((coords[c][0] + k, coords[c][1] - (deltas[c] - k)))
        point_sets[c].add((coords[c][0] - k, coords[c][1] - (deltas[c] - k)))

for p in set().union(*point_sets.values()):
    if p in point_sets[1] and p in point_sets[2] and p in point_sets[3]:
        print("Part 2: ", p)