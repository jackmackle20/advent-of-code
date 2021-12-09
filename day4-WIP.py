import get_data
from aocd import submit
import numpy as np

data = get_data.pull_data(4)
data = data.splitlines()

draw = list(map(int, data[0].split(',')))
boards = [i.split(" ") for i in data[1:]]
board_idxs = [idx for idx, i  in enumerate(boards) if len(i) == 1]

board_split = []

for idx, i in enumerate(board_idxs[1:]):
    e = i
    s = board_idxs[idx]
    board_split.append(boards[s + 1 :e])


print(board_split)