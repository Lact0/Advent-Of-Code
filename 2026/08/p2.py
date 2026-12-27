
seed = ""
pass_start = 0
pass_len = 0
with open("tbig.txt", "r") as file:
    seed = file.__next__().strip().split()[-1]
    pass_start = int(file.__next__().strip().split()[-1]) + 100000000000000
    pass_len = int(file.__next__().strip().split()[-1])

seed_len = len(seed)



def triangle(n):
    return (n * (n + 1)) // 2

def step_num(n):
    for i in range(n + 2):
        if triangle(i) > n:
            return i

def get_char(ind): # returns (bool, int/char), bool is true if should continue
    if ind < seed_len:
        return False, seed[ind]

    ind -= seed_len
    step = step_num(ind)
    step_ind = ind - triangle(step - 1)
    eq_ind = step - 1 + (step - step_ind - 1)
    # print(f"IND: {ind}, STEP: {step}, STEP_IND: {step_ind}")

    # eq_ind += seed_len
    return True, eq_ind


    #subtract seed len (so first added thing is index 0).
    # the step number it was added in is the smallest triangle number > than its index.
    # 1223334444
    # 0123456789

def iter_get_char(ind):
    while True:
        b, r = get_char(ind)
        # print(ind, r)
        if not b: return r
        ind = r


s = ""
for i in range(pass_len):
    s += iter_get_char(pass_start - 1 + i)
print(s)