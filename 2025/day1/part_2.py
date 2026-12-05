with open("2025/day1/input.txt") as input:
    input = input.read().split("\n")

pos = 50
password = 0 

for i in input:
    dir = i[0]
    dist = int(i[1:])

    prev_pos = pos

    if dir == 'L':
        pos = pos - dist
        pos_ = pos % 100

    else:
        pos = pos + dist
        pos_ = pos % 100

    # flips
    if (prev_pos < 0 and pos > 0) or (prev_pos > 0 and pos < 0):
        if dist < 100:
            password += 1
        else:
            password += dist // 100
    
    # doesn't flip
    else:
        if dist < 100:
            if (abs(pos) // 100) * 100 in [x for x in range(0, 100^2, 100)]:
                password += 1

        else:
            password += dist // 100

    # lands on 0
    if pos % 100 == 0:
        password += 1
        pos = 0
    
    print(prev_pos, pos, pos_, password)

print(f"Answer: {password}")
