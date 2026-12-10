file = open(r"2026/Inputs/Day 10 Input.txt", "r")

grids = [g.split('\n') for g in file.read().split('\n\n')]

def gen_grids(lines): # Generate a subregion grid for each robot in a region, assuming equal width and robot in top left of each subregion
    r = len([c for c in lines[1] if c == '@'])
    w = len(lines[0]) // r
    return [[l[i*w:(i + 1)*w + 1] for l in lines] for i in range(r)]

def dist(r): # Minimum path distance from top left to bottom right over a region r
    w, h = len(r[0]), len(r)

    curr, target = set([1 + 1j]), (w - 1) + (h - 1)*1j
    dirs = [1, -1, 1j, -1*1j]

    costs = {1+1j: 0}

    while len(curr) > 0:
        input(curr)
        new_curr = set()

        for z in curr:
            for dz in dirs:
                if z + dz not in costs or costs[z] + 1 < costs[z + dz]:
                    new_curr.add(z + dz)
                    costs[z + dz] = costs[z] + 1

        curr = new_curr

    return costs[target]


r = gen_grids(grids[0])[0]

print(dist(r))