import os
import sys

with open(os.path.join(os.path.dirname(sys.argv[0]), "day1_input.txt")) as day1_input:
    input = day1_input.read().split("\n\n")

elves = [i.split("\n") for i in input]

total_cals = []

for elf in elves:
    elf_int = list(map(int, elf))
    total_cals.append(sum(elf_int))

def solve_a():
    print(max(total_cals))

def solve_b():
    sorted_total_cals = total_cals
    sorted_total_cals.sort()
    print(sum(sorted_total_cals[-3:]))
    
solve_a()
solve_b()




        
