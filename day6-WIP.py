import get_data
from aocd import submit
from collections import defaultdict

data = get_data.pull_data(6)
initial = list(map(int, data.split(",")))

def solution(initial, days):
    initial_list = initial
    current_state = defaultdict(int)

    for i in initial_list:
        current_state[i] += 1

    for i in range(days):
        next_day = defaultdict(int)

        for timer, count in current_state.items():
            next_timer = timer - 1

            if next_timer < 0:
                next_timer = 6
                next_day[8] += count

            next_day[next_timer] += count
        
        current_state = next_day

    return sum(current_state.values())

submit(solution(initial, 80),
    part="a",
    day=6,
    year=2021)

submit(solution(initial, 256),
    part="b",
    day=6,
    year=2021)



