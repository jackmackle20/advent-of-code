with open("2026/day_1/day_1_input.txt") as input:
    input = input.read().split("\n")

unique = {}

for i in input:
    if i not in unique.keys():
        unique[i] = 1
    
    else:
        unique[i] += 1

sort = sorted(unique, key=unique.get, reverse=True)
sort_2 = sorted(unique, key=unique.get, reverse=False)

ans_1 = int(sort[0]) * int(sort[1]) * int(sort[2])
ans_2 = int(sort_2[0]) * int(sort_2[1]) * int(sort_2[2])

print(ans_1)
print(ans_2)