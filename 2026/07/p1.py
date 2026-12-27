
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

print(location("SHOVEL"))
# X = RDJ
# RDJ needs FTH
# FTH either needs RRP or (VSPWBT and DFGK)