import os
import sys
import numpy as np
#first is row, second is column np

with open(os.path.join(os.path.dirname(sys.argv[0]), "day12_input.txt")) as day12_input:
    input = day12_input.read().split("\n")
    
input = [list(x) for x in input]
h, w = np.shape(input)

input_int = []
for i in input:
    temp = []
    for j in i:
        _int = ord(j)
        temp.append(_int)
    input_int.append(temp)

input = np.array(input_int, dtype=int)

S = np.where(input == 83)
E = np.where(input == 69)

cur_loc = S
cur_val = 96

if cur_loc[0] == 0:
    up_val = None
    up_loc = None
else:
    up_loc = [cur_loc[0] - 1, cur_loc[1]]
    up_val = input[up_loc[0], up_loc[1]]

if cur_loc[0] == h:
    down_val = None
    down_loc = None
else:
    down_loc = [cur_loc[0] + 1, cur_loc[1]]
    down_val = input[down_loc[0], down_loc[1]]

if cur_loc[1] == 0:
    left_val = None
    left_loc = None
else: 
    left_loc = [cur_loc[0], cur_loc[1] - 1]
    left_val = input[down_loc[0], down_loc[1]]

if cur_loc[1] == w:
    right_val = None
    right_loc = None
else:
    right_loc = [cur_loc[0], cur_loc[1] + 1]
    right_val = input[right_loc[0], right_loc[1]]

