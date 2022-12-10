import os
import sys
import numpy as np

with open(os.path.join(os.path.dirname(sys.argv[0]), "day10_input.txt")) as day10_input:
    input = day10_input.read().split("\n")
    
x = 1
list_x = []

for idx, i in enumerate(input):
    if i[0:4] == "addx":
        val = int(i.split(" ")[1])
        list_x.append(x)
        list_x.append(x)
        x += val
    else:
        list_x.append(x)

ans_a = 0

for i in [20, 60, 100, 140, 180, 220]:
    ans_a += list_x[i - 1] * i

row_1, row_2, row_3, row_4, row_5, row_6 = "", "", "", "", "", ""

for idx, i in enumerate(list_x):
    sprite_pos = [i for i in range(i - 1, i + 2)]
    
    if idx in range(0, 40):
        if idx in sprite_pos:
            row_1 += "#"
        else:
            row_1 += "."

    elif idx in range(40, 80):
        if idx - 40 in sprite_pos:
            row_2 += "#"
        else:
            row_2 += "."
    
    elif idx in range(80, 120):
        if idx - 80 in sprite_pos:
            row_3 += "#"
        else:
            row_3 += "."
    
    elif idx in range(120, 160):
        if idx - 120 in sprite_pos:
            row_4 += "#"
        else:
            row_4 += "."
    
    elif idx in range(160, 200):
        if idx - 160 in sprite_pos:
            row_5 += "#"
        else:
            row_5 += "."
            
    elif idx in range(200, 240):
        if idx - 200 in sprite_pos:
            row_6 += "#"
        else:
            row_6 += "."

for i in [row_1, row_2, row_3, row_4, row_5, row_6]:
    print(i)