import os
import sys
import numpy as np
import re

with open(os.path.join(os.path.dirname(sys.argv[0]), "day13_input.txt")) as day13_input:
    input = day13_input.read().split("\n\n")
    
input = [i.split("\n") for i in input]
_input = []

for i in input:
    temp = []
    _input.append(temp)
    for j in i:
        temp.append(eval(j))

def compare_int(left, right):
    