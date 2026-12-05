with open("2026/day_4/day_4_input.txt") as input:
    input = input.read().split("\n")

combined = "".join(input)
len_combined = len(combined)

for i in range(0, len(combined) + 1):
    p = combined[0:i]
    res = []

    for idx, c in enumerate(list(p)):

        max_ps = len_combined // i

        for x in range(0, max_ps):
            lf = combined[idx + x * i]

            if lf == '?':
                res.append('m')
            
            elif c == '?':
                c = lf
                res.append('m')

            elif c != lf:
                print(f'no match - sequence: {p}, char: {c}, looking for: {lf}')
                res.append('nm')

            else:
                res.append('m')
                print(f'match - sequence: {p}, char: {c}, looking for: {lf}')

    print(res)

    if set(res) == {'m'}:
        print(p, len(p))
        break