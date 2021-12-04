import os
from aocd.models import Puzzle

def pull_data(day):
    token = open("/Users/jackmackle/py_work/advent-of-code/token", "r")
    os.environ["AOC_SESSION"] = token.read()

    puzzle = Puzzle(year=2021, day=day)
    return puzzle.input_data    