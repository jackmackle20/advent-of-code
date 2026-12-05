with open("2025/day1/input.txt") as input:
    input = input.read().split("\n")

pos = 50
password = 0 

for i in input:
    dir = i[0]
    dist = int(i[1:])

    if dir == 'L':
        pos = pos - dist
    else:
        pos = pos + dist
    
    if pos == 0 or pos % 100 == 0:
        password += 1
    
print(f"Answer: {password}")

