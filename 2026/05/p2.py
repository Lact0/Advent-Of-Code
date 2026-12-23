
buttons = []
with open("tbig.txt", "r") as file:
    for line in file:
        for b in line.strip().split():
            buttons.append(b[1:-1])

def apply_button(n, b):
    if b[0] == '*':
        return n * int(b[1])
    elif b[0] == '/':
        return n // int(b[1])
    elif '->' in b:
        n1 = b[0]
        n2 = b[3]
        return int(str(n).replace(n1, n2))
    elif "oct" == b:
        return int(oct(n)[2:])
    elif "bksp" == b:
        return n // 10
    else:
        return n * 10 + int(b)


seen = set()

search = [0]
while search:
    n = search.pop()
    for b in buttons:
        new_n = apply_button(n, b)
        if new_n > 9999: continue
        if new_n in seen: continue
        search.append(new_n)
        seen.add(new_n)

print(sum(seen))
