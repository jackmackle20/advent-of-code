import os
import sys
import numpy as np
import re
import functools

with open(os.path.join(os.path.dirname(sys.argv[0]), "day14_input.txt")) as day14_input:
    input = day14_input.read().split("\n")
    
input = [i.split("->") for i in input]
_input = []
for i in input:
    temp = []
    _input.append(temp)
    for j in i:
        vals = j.strip().split(",")
        vals = [int(x) for x in vals]
        temp.append(vals)

print(_input)


