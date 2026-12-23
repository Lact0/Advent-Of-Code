
inp = []
with open("tbig.txt", "r") as file:
    for line in file:
        inp.append(line.strip())

points = set()
for i in range(len(inp)):
    for j in range(len(inp[i])):
        if inp[i][j] == '#':
            points.add((i, j))


# p2 row is >= p1 row, p2 col is > p1 col
def is_square(p1, p2):
    dr = p2[0] - p1[0] # is >= 0
    dc = p2[1] - p1[1] # is > 0
    p3 = (p2[0] + dc, p2[1] - dr)
    p4 = (p3[0] - dr, p3[1] - dc)
    return (p3 in points) and (p4 in points)

total = 0
for p in points:
    for np in points:
        if np[0] >= p[0] and np[1] > p[1] and is_square(p, np):
            total += 1

print(total)