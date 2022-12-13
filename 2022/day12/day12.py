import os
import sys
import numpy as np
#first is row, second is column np

with open(os.path.join(os.path.dirname(sys.argv[0]), "day12_input.txt")) as day12_input:
    input = day12_input.read().split("\n")

input_int = []
for i in input:
    temp = []
    for j in i:
        _int = ord(j)
        temp.append(_int)
    input_int.append(temp)

print(input_int)