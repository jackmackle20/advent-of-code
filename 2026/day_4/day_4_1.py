with open("2026/day_4/day_4_input.txt") as input:
    input = input.read().split("\n")

options = ['r', 'o', 'y', 'g', 'b', 'v']

def part_a():
    ans_a = 0

    for idx, line in enumerate(input):
        combos = [""]

        for ch in line:

            new_combos = []

            for prefix in combos:

                if ch == "?":
                    for opt in options:
                        new_combos.append(prefix + opt)
                else:
                    new_combos.append(prefix + ch)
            
            combos = new_combos

        factors = [] 

        for i in combos:
            max = len(i)

            for j in range(1, max + 1):
                factor = i[0:j]
                repeated = factor * 10

                if i == repeated[0:len(i)]:
                    factors.append(factor)
            
        min_ = min(len(x) for x in factors)
        ans_a += min_

        if idx % 10 == 0:
            print(idx)

    print(ans_a)


part_a()