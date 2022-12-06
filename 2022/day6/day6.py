import os
import sys

with open(os.path.join(os.path.dirname(sys.argv[0]), "day6_input.txt")) as day6_input:
    input = day6_input.read().split("\n")[0]

def solve_a():
    for i in range(0, len(input) + 1):
        packet = input[i:i+4]
        
        if len(list(set(list(packet)))) == 4:
            print(i + 4)
            break

#solve_a()

def solve_b():
    for i in range(0, len(input) + 1):
        packet = input[i:i+14]
        
        if len(list(set(list(packet)))) == 14:
            print(i + 14)
            break

solve_b()