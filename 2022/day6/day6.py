import os
import sys

with open(os.path.join(os.path.dirname(sys.argv[0]), "day6_input.txt")) as day6_input:
    input = day6_input.read().split("\n")[0]

def solve(n):
    for i in range(0, len(input) + 1):
        packet = input[i:i+n]
        
        if len(set(list(packet))) == n:
            print(i + n)
            break

solve(4)
solve(14)