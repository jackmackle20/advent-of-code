with open("2026/day_2/day_2_input.txt") as input:
    input = list(input.read())

base = ['r', 'o', 'y', 'g', 'b', 'v']
start_idx = 0
dist = 0

for i in input:
    idx = base.index(i)
    move = idx - start_idx
    start_idx = idx

    if move == 0:
        dist += 6
    elif move < 0:
        inc = 6 + move
        dist += inc
    else:
        dist += move

print(dist)
