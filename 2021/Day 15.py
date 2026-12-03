from functools import cache
file = open(r"2021/Inputs/Day 15 Input.txt", "r")

lines = file.read().split('\n')
w, h = len(lines[0]), len(lines)

neighbours = {}
levels = {}


for i, e in enumerate(''.join(lines)): # Find the neighbouring indices in the grid for each index
    adj = set([i + 1, i - 1, i + w, i - w])
    if i % w == 0:
        adj -= set([i - 1])
    elif i % w == w - 1:
        adj -= set([i + 1])
    if i // w == 0:
        adj -= set([i - w])
    elif i // w == h - 1:
        adj -= set([i + w])
    neighbours[i] = adj
    levels[i] = int(e)

@cache
def min_path(start, target, mod): # Find the lowest cost of getting to each a target piece of a tile affected by a modifier
    risks = {} # Current lowest risk to get to each index
    edge = [(start, 0)] # Keep track of each path in the form of a tuple (current index, cumulative risk total)
    while len(edge) > 0:    
        lead_risks = {}
        for e in edge:
            lead_risks[e[0]] = lead_risks.get(e[0], []) + [e[1]]
        edge = [(i, min(lead_risks[i])) for i in lead_risks if i not in risks or min(lead_risks[i]) < risks[i]]
        new_edge = []
        for e in edge:
            risks[e[0]] = e[1]
            for adj in neighbours[e[0]]:
                mod_level = levels[adj] + mod
                if mod_level > 9:
                    mod_level = 1
                new_risk = mod_level + e[1]
                if adj not in risks or new_risk < risks[adj]:  
                    new_edge.append((adj, new_risk))
        edge = new_edge
    return risks[target]

print("Part 1: ", min_path(0,99,0))

first_edge = [9 * i for i in range(1, 12)] + [i for i in range(91, 99)]
print(first_edge)