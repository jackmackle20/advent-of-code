with open("2026/day_3/day_3_input.txt") as input:
    input = input.read().split("\n")

y_max = len(input)
x_max = len(input[0])
indices = []
squares = 0

for r, i in enumerate(input):
    for c, j in enumerate(list(i)):
        if j == '#':
            indices.append([r, c])

def part_a():
    squares = 0
    for r, c in indices:
        for r_, c_ in indices:
            if r >= r_ or c >= c_:
                continue

            if (r_ - r == c_ - c) and [r, c_] in indices and [r_, c] in indices:
                squares += 1
    
    return print(f"ans_a = {squares}")

def part_b():
    squares = 0

    for r, c in indices:
        for r_, c_ in indices:
            if r_ > r and c_ >= c:
                x = r_ - r
                y = c_ - c

                r1 = r + y
                c1 = c - x

                r2 = r_ + y
                c2 = c_ - x

                if ([r1, c1] in indices) and ([r2, c2] in indices):
                    squares += 1

    return print(f"ans_b = {squares}")


part_a()
part_b()

