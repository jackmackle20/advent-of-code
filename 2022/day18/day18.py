import os
import sys

with open(os.path.join(os.path.dirname(sys.argv[0]), "day18_input.txt")) as day18_input:
    input = day18_input.read().split("\n")

input = [eval(i) for i in input]

total = 0

for idx, i in enumerate(input):
    temp = input[:idx] + input[idx + 1:]
    exposed = 6
    for j in temp:
        if i[0] == j[0] and i[1] == j[1] and (j[2] - 1 <= i[2] <= j[2] + 1):
            exposed -= 1
            
        if i[0] == j[0] and i[2] == j[2] and (j[1] - 1 <= i[1] <= j[1] + 1):
            exposed -= 1
        
        if i[2] == j[2] and i[1] == j[1] and (j[0] - 1 <= i[0] <= j[0] + 1):
            exposed -= 1
    
    total += exposed

print(total)