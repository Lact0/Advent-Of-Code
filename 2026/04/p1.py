
# Dictionaries are letter: [indices]
inp = []
with open("tbig.txt", "r") as file:
    for line in file:
        line = line.strip()
        d = {}
        for i in range(len(line)):
            if line[i] != '?':
                d.setdefault(line[i], [])
                d[line[i]].append(i)
        inp.append(d)

# print(inp)

def test_len(dic, n):
    d = {}
    for char in dic:
        for ind in dic[char]:
            m = ind % n
            if (m in d) and d[m] != char:
                return False
            d[m] = char
    return True

total = 0
for dic in inp:
    n = 1
    while True:
        if test_len(dic, n):
            total += n
            # print(n)
            break
        n += 1
print(total)