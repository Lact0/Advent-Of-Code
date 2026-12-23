
inp = []
with open("tbig.txt", "r") as file:
    for line in file:
        inp.append(line.strip())

points = set()
for i in range(len(inp)):
    for j in range(len(inp[i])):
        if inp[i][j] == '#':
            points.add((i, j))


# takes diagonal points
def is_square(p1, p2):
    return (p2[0] - p1[0] == p2[1] - p1[1]) and \
           ((p1[0], p2[1]) in points) and \
           ((p2[0], p1[1]) in points)

total = 0
for p in points:
    for np in points:
        if np[0] > p[0] and np[1] > p[1] and is_square(p, np):
            total += 1

print(total)