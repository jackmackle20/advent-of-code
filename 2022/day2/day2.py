import os
import sys

with open(os.path.join(os.path.dirname(sys.argv[0]), "day2_input.txt")) as day2_input:
    input = day2_input.read().split("\n")

def solve_a():
    results = {"A X": 4,
           "A Y": 8,
           "A Z": 3,
           "B X": 1,
           "B Y": 5,
           "B Z": 9,
           "C X": 7,
           "C Y": 2,
           "C Z": 6}
    
    score = 0
    for i in input:
        score += results[i]

    print(score)

def solve_b():
    results = {"A X": 3,
               "A Y": 4,
               "A Z": 8,
               "B X": 1,
               "B Y": 5,
               "B Z": 9,
               "C X": 2,
               "C Y": 6,
               "C Z": 7}
    
    score = 0
    score = 0
    for i in input:
        score += results[i]

    print(score)

solve_a()
solve_b()