import os
import sys
import numpy as np
import re

with open(os.path.join(os.path.dirname(sys.argv[0]), "day5_input.txt")) as day5_input:
    input = day5_input.read().split("\n")

def solve_a():
    init_dict = {1:[], 2:[], 3:[], 4:[], 5:[], 6:[], 7:[], 8:[], 9:[]}
    
    for i in input[0:8]:
        slice = 1
        for j in range(1, 10):
            if i[slice] != " ":
                init_dict[j].append(i[slice])
            slice += 4
    
    moves = [i.split(" ") for i in input[10:]]
    
    #init_dict[1] = init_dict[1][3:]
    
    for move in moves:
        crates = init_dict[int(move[3])][0:int(move[1])]
        #crates.reverse()
        init_dict[int(move[3])] = init_dict[int(move[3])][int(move[1]):]
        init_dict[int(move[5])] = crates + init_dict[int(move[5])]
    
    print(init_dict)
    ans = ""
    for i in range(1,10):
        ans += init_dict[i][0]
    print(ans)
        
solve_a()