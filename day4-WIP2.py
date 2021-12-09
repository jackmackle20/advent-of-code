import get_data
from aocd import submit
import numpy as np

data = get_data.pull_data(4)
draw = list(map(int, data.split()[0].split(",")))
boards = list(map(int, data.split()[1:]))

ncols = 5
nrows = int(len(boards)/5)
boards = np.reshape(boards, (nrows, ncols))

rows = []
cols = []

for i in draw:
    rows.append(list(np.where(boards == i)[0]))
    cols.append(list(np.where(boards == i)[1]))




