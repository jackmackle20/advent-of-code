import os
import sys
import numpy as np

with open(os.path.join(os.path.dirname(sys.argv[0]), "day9_input.txt")) as day9_input:
    input = day9_input.read().split("\n")
    
def solve_a():
    hx, hy = 0, 0 
    tx, ty = 0, 0 

    change = {"L" : [-1, 0],
            "R" : [1, 0],
            "U" : [0, 1],
            "D" : [0, -1]}

    visited = [[0,0]]

    for i in input:
        dir = i.split(" ")[0]
        dis = int(i.split(" ")[1]) 
        
        dx, dy = change[dir]
        
        for i in range(dis):
            hx += dx
            hy += dy
            
            while max(abs(tx - hx), abs(ty - hy)) > 1:
                if abs(tx - hx) > 0:
                    if hx > tx:
                        tx += 1
                    else:
                        tx -= 1
                if abs(ty - hy) > 0:
                    if hy > ty:
                        ty += 1
                    else:
                        ty -= 1
                
                visited.append([tx, ty])

    visited = list(map(tuple, visited))
    unique = list(dict.fromkeys(visited))
    print(len(unique))

hx, hy = 0, 0
tx, ty = 0, 0 

change = {"L" : [-1, 0],
            "R" : [1, 0],
            "U" : [0, 1],
            "D" : [0, -1]}

visited = [[0,0]]

for i in input:
    dir = i.split(" ")[0]
    dis = int(i.split(" ")[1]) 
    dx, dy = change[dir]
    
    for i in range(dis):
        hx += dx
        hy += dy 
        
            
    
    
    
    
    