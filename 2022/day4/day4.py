import os
import sys
import numpy as np

with open(os.path.join(os.path.dirname(sys.argv[0]), "day4_input.txt")) as day4_input:
    input = day4_input.read().split("\n")

def solve():
    ans_a = 0
    ans_b = 0
    
    for pairs in input:
        pairs = pairs.split(",")
        pair_1_s, pair_1_e = pairs[0].split("-")[0], pairs[0].split("-")[1]
        pair_2_s, pair_2_e = pairs[1].split("-")[0], pairs[1].split("-")[1]
        
        pair_1_range = [i for i in range(int(pair_1_s), int(pair_1_e) + 1)]
        pair_2_range = [i for i in range(int(pair_2_s), int(pair_2_e) + 1)]
        
        one_in_two = np.isin(pair_1_range, pair_2_range)
        two_in_one = np.isin(pair_2_range, pair_1_range)
        
        if set(one_in_two) == {True} or set(two_in_one) == {True}:
            ans_a += 1
        
        overlap = [i for i in pair_1_range if i in pair_2_range]
        
        if len(overlap) > 0:
            ans_b += 1
        
    print(ans_a)
    print(ans_b)

solve()

