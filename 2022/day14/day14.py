import os
import sys
import numpy as np
import re
import functools

with open(os.path.join(os.path.dirname(sys.argv[0]), "day14_input.txt")) as day14_input:
    input = day14_input.read().split("\n")

input = [list(map(eval, line.split("->"))) for line in input]

rock = set()
abyss = 0

for line in input:
    for (x1, y1), (x2, y2) in zip(line, line[1:]):
        x1, x2 = sorted([x1, x2])
        y1, y2 = sorted([y1, y2])
        
        for x in range(x1, x2 + 1):
            for y in range(y1, y2 + 1):
                rock.add(x + y * 1j)
                abyss = max(abyss, y + 1)

def part_1():
    t = 0

    while True:
        s = 500
        while True:
            if s.imag >= abyss:
                print(t)
                exit(0)
            if s + 1j not in rock:
                s += 1j
                continue
            if s + 1j - 1 not in rock:
                s += 1j - 1
                continue
            if s + 1j + 1 not in rock:
                s += 1j + 1
                continue
            rock.add(s)
            t += 1
            break

def part_2():
    t = 0

    while 500 not in rock:
        s = 500
        while True:
            if s.imag >= abyss:
                break
            if s + 1j not in rock:
                s += 1j
                continue
            if s + 1j - 1 not in rock:
                s += 1j - 1
                continue
            if s + 1j + 1 not in rock:
                s += 1j + 1
                continue
            break
        rock.add(s)
        t += 1

    print(t)
    
part_2()