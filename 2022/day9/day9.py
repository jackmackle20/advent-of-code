import os
import sys
import numpy as np

with open(os.path.join(os.path.dirname(sys.argv[0]), "day9_input.txt")) as day9_input:
    input = day9_input.read().split("\n")
    
change = {"L" : [-1, 0],
            "R" : [1, 0],
            "U" : [0, 1],
            "D" : [0, -1]}
    
def solve_a():
    hx, hy = 0, 0 
    tx, ty = 0, 0 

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

def solve_b():
    rope = [(0,0)] * 10
    visited = set()
    
    for i in input:
        dir = i.split(" ")[0]
        dis = int(i.split(" ")[1])
        
        dx, dy = change[dir]
        
        for j in range(dis):
            hx, hy = rope[0]
            rope[0] = hx + dx, dy + dy
            
            for i in range(1, len(rope)):
                px, py = rope[i - 1]
                kx, ky = rope[i]
                
                while max(abs(kx - px), abs(ky - py)) > 1:
                    if abs(kx - px) > 0:
                        if px > kx:
                            kx += 1
                        else:
                            kx -= 1
                    if abs(ky - py) > 0:
                        if py > ky:
                            ky += 1
                        else:
                            ky -= 1
                rope[i] = kx, ky
            
            visited.add(rope[-1])
            
    return len(visited)

print(solve_b())