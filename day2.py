import get_data
from aocd import submit

data = get_data.pull_data(2)
data = [i.split() for i in data.splitlines()]

def get_position(data): 
    units = [int(i[1]) for i in data]
    direction = [i[0] for i in data]
    vectors = zip(direction, units)

    forward = []
    down = []
    up = []

    for direction, units in vectors:
        if direction == "forward":
            forward.append(units)
        elif direction == "down":
            down.append(units)
        else:
            up.append(units)

    horizontal = sum(forward)
    depth = sum(down) - sum(up)

    return (horizontal * depth) 

def get_position_2(data):
    units = [int(i[1]) for i in data]
    direction = [i[0] for i in data]
    vectors = zip(direction, units)

    horizontal = 0 
    depth = 0
    aim = 0

    for direction, units in vectors:
        if direction == "forward":
            horizontal += units
            depth += aim*units
        elif direction == "down":
            aim += units
        else:
            aim -= units

    return horizontal * depth

submit(get_position(data),
    part="a",
    day=2,
    year=2021)

submit(get_position_2(data),
    part="b",
    day=2,
    year=2021)
