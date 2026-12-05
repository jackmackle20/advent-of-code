with open("2026/day_5/day_5_input.txt") as input:
    input = input.read().split(" ")

combos = []

for a in input:
    combos.append([a])
    for b in input:
        combos.append([a, b])
        for c in input:
            combos.append([a, b, c])

# combos = [['[9]', '[/2]', '[/2]']]
# combos = [['[9]', '[*9]', '[1->9]']]
# combos = [['[9]', '[oct]', '[bksp]']]

vals = []

for i in combos:
    val = 0

    for j in i:
        if j[1] == '*':
            val = val * int(j[2])
        elif j[1] == '/':
            val = val // int(j[2])
        elif j[2] == '-':
            s = list(str(val))
            for idx, x in enumerate(s):
                if x == j[1]:
                    s[idx] = j[4]
            s_ = "".join(s)
            val = int(s_)
        elif j[1] == 'o':
            val = int(format(val, 'o'))
        elif j[1] == 'b':
            if len(str(val)) > 1:
                s = str(val)
                s = s[:-1]
                s_ = int(s)
                val = s_
            else:
                val = 0
        else:
            s = str(val)
            s = s + j[1]
            s_ = int(s)
            val = s_

    vals.append(val)

unique = set(vals)

ans_a = 0

for i in unique:
    ans_a += i

print(ans_a)
    
