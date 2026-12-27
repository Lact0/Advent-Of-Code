
seed = ""
pass_start = 0
pass_len = 0
with open("tbig.txt", "r") as file:
    seed = file.__next__().strip().split()[-1]
    pass_start = int(file.__next__().strip().split()[-1])
    pass_len = int(file.__next__().strip().split()[-1])


def step(s, n):
    return s + s[n - 1: 2*n - 1][::-1]

i = 1
while len(seed) < pass_start + pass_len:
    seed = step(seed, i)
    i += 1

print(seed[pass_start - 1 : pass_start - 1 + pass_len])
