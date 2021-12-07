import get_data
from aocd import submit
import numpy as np

data = get_data.pull_data(4)
data = data.splitlines()

draw = list(map(int, data[0].split(',')))
boards = [i.split(" ") for i in data[1:]]
board_idxs = [idx for idx, i  in enumerate(boards) if len(i) == 1]

print(board_idxs)