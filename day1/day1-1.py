
import os
import numpy as np
from aocd.models import Puzzle
from aocd import submit

token = open("/Users/jackmackle/py_work/advent-of-code/token", "r")
os.environ["AOC_SESSION"] = token.read()

puzzle = Puzzle(year=2021, day=1)
data = puzzle.input_data
data = [int(i) for i in data.splitlines()]

def depth_tracker(data):
    return sum(x<y for x,y in zip(data, data[1:]))

def depth_track_2(data):
    sw_depths = []
    for i in range(len(data)):
        sw_depths.append(sum(data[i:i+3]))

    return sum(x<y for x,y in zip(sw_depths, sw_depths[1:]))

submit(depth_tracker(data), 
    part="a",
    day=1,
    year=2021
)

submit(depth_track_2(data),
    part="b",
    day=1,
    year=2021)

    