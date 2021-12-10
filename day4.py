import get_data
from aocd import submit
import numpy as np

data = get_data.pull_data(4)
data = data.splitlines()

draw = [int(i) for i in data[0].split(",")]

boards = data[1:]
boards = [list(map(int, i.split())) for i in boards]