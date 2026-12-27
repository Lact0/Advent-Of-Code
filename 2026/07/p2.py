import sympy as sp


inp = []
with open("tbig.txt", "r") as file:
    for line in file:
        inp.append(line.strip())


def location(s):
    instr = ""
    for i in inp:
        if i.split()[0] == s:
            instr = i

    spl = instr.split()
    if "between" in spl:
        x1, y1 = location(spl[-3])
        x2, y2 = location(spl[-1])
        return (int((x1 + x2) / 2), int((y1 + y2) / 2))
    elif "from" in spl:
        cx, cy = location(spl[-1])
        dx, dy = [int(i) for i in spl[-3].split(",")]
        return (cx + dx, cy + dy)
    else:
        x, y = [int(i) for i in spl[-1].split(',')]
        return (x, y)

# print(location("SHOVEL"))


vars = set()
for instr in inp:
    spl = instr.split()
    vars.add(spl[0])
    if "between" in spl:
        vars.add(spl[-3])
        vars.add(spl[-1])
    elif "from" in spl:
        vars.add(spl[-1])

vars = list(vars)
vti = {item: i for i, item in enumerate(vars)}

num_instr = len(inp)
num_vars = len(vars)

xmat = sp.zeros(num_instr, num_vars + 1)
ymat = sp.zeros(num_instr, num_vars + 1)

for i, instr in enumerate(inp):
    spl = instr.split()
    if "between" in spl:
        A, B, C = spl[0], spl[-1], spl[-3]
        xmat[i, vti[A]], ymat[i, vti[A]] = 2, 2
        xmat[i, vti[B]], ymat[i, vti[B]] = -1, -1
        xmat[i, vti[C]], ymat[i, vti[C]] = -1, -1

    elif "from" in spl:
        A, B = spl[0], spl[-1]
        dx, dy = [int(i) for i in spl[-3].split(",")]
        xmat[i, vti[A]], ymat[i, vti[A]] = 1, 1
        xmat[i, vti[B]], ymat[i, vti[B]] = -1, -1
        xmat[i, -1], ymat[i, -1] = dx, dy

    else:
        A = spl[0]
        x, y = [int(i) for i in spl[-1].split(',')]
        xmat[i, vti[A]], ymat[i, vti[A]] = 1, 1
        xmat[i, -1], ymat[i, -1] = x, y


xrref, xpivots = xmat.rref()
yrref, ypivots = ymat.rref()
# print(xmat)
# print(xrref)
# print("PIVOTS:", xpivots)

search = "X"
row = xpivots.index(vti[search])
print(f"SOLUTION FOR {search}'s ROW: {row}")
print(f"{search}'s COORDS: {xrref[row, -1]}, {yrref[row, -1]}")
# print(xmat[])

# X = RDJ
# RDJ needs FTH
# FTH either needs RRP or (VSPWBT and DFGK)