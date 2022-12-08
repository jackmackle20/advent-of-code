import os
import sys
import numpy as np

with open(os.path.join(os.path.dirname(sys.argv[0]), "day8_input.txt")) as day8_input:
    input = day8_input.read().split("\n")

input = [list(x) for x in input]
input = np.array(input, dtype=int)

h, w = np.shape(input)

in_vis_trees = 0

for i in range(1, w - 1):
    for j in range(1, h - 1):
        tree = input[i, j]

        n_bottom = input[i + 1:w, j]
        n_top = input[0:i, j]
        n_left = input[i, 0:j]
        n_right = input[i, j + 1:h]
        
        for x in [n_bottom, n_top, n_right, n_left]:
            if set(tree > x) == {True}:
                in_vis_trees += 1
                break
                     
out_vis_trees = h*2 + w*2 - 4 
tot_vis_trees = in_vis_trees + out_vis_trees

#print(tot_vis_trees)
scenic_scores = []

for i in range(0, w):
    for j in range(0, h):
        tree = input[i, j]

        n_bottom = input[i + 1:w, j]
        n_top = input[0:i, j]
        n_left = input[i, 0:j]
        n_right = input[i, j + 1:h]
        
        #print(n_bottom, n_top, n_right, n_left)
        
        scenic_score = 1
        for y in [n_bottom, np.flip(n_top), n_right, np.flip(n_left)]:
            if len(y) != 0:
                if tree > max(y):
                    scenic_score *= len(y)
            
            for idx, z in enumerate(y):
                if tree <= z:
                    #print(tree, idx + 1)
                    scenic_score *= idx + 1
                    break
        #print(f"score {scenic_score}")
        scenic_scores.append(scenic_score)

print(max(scenic_scores))