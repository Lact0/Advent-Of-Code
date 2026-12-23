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

# I am disgusted by this as well but it's easy to write
def point_dist_from(fro, to):
    queue = [(fro, 0)]
    seen = set([fro])
    points = []
    while queue:
        p, d = queue.pop(0)
        if p == to: return d
        if d == dist: points.append(p)
        for next in adj[p]:
            if next in seen: continue
            seen.add(next)
            queue.append((next, d + 1))
    return points

n = 2026

# 122:  (20, 66)
# 1323: (60, 26)
# 
# 751:  (20, 26)

#desmos => (34, 52)

d1 = point_dist_from(122, n)
d2 = point_dist_from(1323, n)
d3 = point_dist_from(751, n)

print(f"DIST FROM 122 to {n}:", d1)
print(f"DIST FROM 1323 to {n}:", d2)
print(f"DIST FROM 751 to {n}:", d3)

s1 = points_with_dist(122, d1)
s2 = points_with_dist(1323, d2)
s3 = points_with_dist(751, d3)

print([n in s for s in [s1, s2, s3]])
# circles = [s1, s2, s3]

# for el in circles[0]:
#     is_good = True
#     for o_diag in circles:
#         if el not in o_diag:
#             is_good = False
#             break
#     if is_good:
#         print(el)
#         print("- ", point_dist_from(1, el))
#         print("- ", point_dist_from(2, el))
#         print("- ", point_dist_from(3, el))
