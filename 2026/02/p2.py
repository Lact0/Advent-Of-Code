offs = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
chars = "roygbv"

inp = []
with open('tbig.txt', "r") as file:
    for line in file:
        inp = line.strip()
inp = [offs[c] for c in inp]
print(inp)

jumps = {}
for n in inp:
    if n in jumps:
        jumps[n] += 1
    else:
        jumps[n] = 1


def dist(start, end):
    return (end - start + 5) % 6 + 1

total = 0
init = 0
for i in range(len(inp)):
    best_jmp = -1
    best_dist = 0
    
    for n in jumps.keys():
        if dist(init, n) > best_dist:
            best_jmp = n
            best_dist = dist(init, n)
    if jumps[best_jmp] == 1:
        del jumps[best_jmp]
    else:
        jumps[best_jmp] -= 1

    print(chars[best_jmp])
    total += best_dist
    init = best_jmp

print(total)