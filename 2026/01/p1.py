inp = []
with open("t2.txt", "r") as file:
    for line in file:
        inp.append(int(line.strip()))

dic = {}
for n in inp:
    if n in dic:
        dic[n] += 1
    else:
        dic[n] = 1

inp = list(set(inp))
inp.sort(key=lambda x: dic[x])
print(inp)
print(dic)
print("MULT: ", inp[-1] * inp[-2] * inp[-3])