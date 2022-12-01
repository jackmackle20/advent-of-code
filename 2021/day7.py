import get_data
from aocd import submit
import numpy as np

data = get_data.pull_data(7)
positions = np.array(list(map(int, data.split(","))))

def solution_a(positions):
    fuel_use = []

    for i in range(np.amax(positions)):
        dist = np.absolute(positions - i)
        fuel = np.sum(dist)
        fuel_use.append(fuel)
    
    return(min(fuel_use))

def solution_b(positions):
    fuel_use = []

    for i in range(np.amax(positions)):
        dist = np.absolute(positions - i)
        fuel = np.sum((dist * (dist + 1))/2)
        fuel_use.append(fuel)

    return(int(min(fuel_use)))

submit(solution_a(positions),
    part="a",
    day=7,
    year=2021)

submit(solution_b(positions),
    part="b",
    day=7,
    year=2021)
