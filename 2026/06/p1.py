from math import *

adj = {}
with open("tbig.txt", "r") as file:
    for line in file:
        line = line.strip()
        l, r = line.split("-")
        n1 = int(l)
        for n2 in [int(x) for x in r.split(',')]:
            adj.setdefault(n1, [])
            adj.setdefault(n2, [])
            adj[n1].append(n2)
            adj[n2].append(n1)

edges = [x for x in adj if len(adj[x]) == 2]
print("EDGES:", edges)
print("SIZE OF GRID:", len(adj))

mid_dist = int((sqrt(len(adj)) - 1) / 2) * 2
print("MID DIST:", mid_dist)

def points_with_dist(n, dist):
    queue = [(n, 0)]
    seen = set([n])
    points = []
    while queue:
        p, d = queue.pop(0)
        if d == dist: points.append(p)
        for next in adj[p]:
            if next in seen: continue
            seen.add(next)
            queue.append((next, d + 1))
    return points


diags = [points_with_dist(n, mid_dist) for n in edges]

for el in diags[0]:
    is_good = True
    for o_diag in diags:
        if el not in o_diag:
            is_good = False
            break
    if is_good:
        print(el)
