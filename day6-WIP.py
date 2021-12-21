import get_data
from aocd import submit
import numpy as np
from datetime import datetime

data = get_data.pull_data(6)
initial = list(map(int, data.split(",")))

def count_fish(initial):
    s = datetime.now() 

    current_state = initial

    for i in range(100):
        next_day = [i - 1 for i in current_state]
        reproduction_count = next_day.count(-1)
        next_day = [6 if i == -1 else i for i in next_day]
        new_fish = [8] * reproduction_count
        current_state = next_day + new_fish

    e = datetime.now()

    return len(current_state), e-s

def count_fish_b(initial):
    s = datetime.now()

    current_state = [3, 4, 3, 1, 2]
    unique_timers = list(set(current_state))
    counts = [current_state.count(i) for i in unique_timers]
    fish_dict = dict(zip(unique_timers, counts))

    for i in range(2):
        

    

    
    e = datetime.now()

    return fish_dict, e-s

#print(count_fish(initial))
print(count_fish_b(initial))
