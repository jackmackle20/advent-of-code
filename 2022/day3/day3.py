import os
import sys
import numpy as np

with open(os.path.join(os.path.dirname(sys.argv[0]), "day3_input.txt")) as day3_input:
    input = day3_input.read().split("\n")
    

def letter_map():
    chars = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
    vals = {}
    for i in range(len(chars)):
        vals[chars[i]] = i+1
    return vals


def solve_a():
    priority_sum = 0

    for rucksack in input:
        halfway_point = len(rucksack)//2
        half_1, half_2 = rucksack[:halfway_point], rucksack[halfway_point:]
        common = (i for i in half_2 if i in half_1)
        common = set(common)
        
        for i in common:
            priority_sum += letter_map()[i]

    print(priority_sum)
    
def solve_b():
    _input = [list(i) for i in input]
    splitter = len(_input) // 3
    split_list = np.array_split(_input, splitter)
    
    priority_sum = 0
    
    for i in split_list:
        common = [j for j in i[0] if j in i[1] and j in i[2]]
        common = set(common)
        
        for i in common:
            priority_sum += letter_map()[i]
    
    print(priority_sum)    

solve_a()
solve_b()