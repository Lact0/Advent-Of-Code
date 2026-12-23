offs = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

inp = []
with open('tbig.txt', "r") as file:
    for line in file:
        inp = line.strip()
inp = [offs[c] for c in inp]
print(inp)

total = 0
init = 0
for n in inp:
    total += (n - init + 6 - 1) % 6 + 1
    init = n

print(total)