import get_data
from aocd import submit
import numpy as np

data = get_data.pull_data(4)
draw = list(map(int, data.split()[0].split(",")))
boards = list(map(int, data.split()[1:]))

ncols = 5
nrows = int(len(boards)/5)
boards = np.reshape(boards, (nrows, ncols))

def check_bingo(boards, draw):
    row_win_idx = []
    col_win_idx = []
    
    for idx, row in enumerate(boards):
        if all(i in draw for i in row):
            row_win_idx.append(idx)

    _boards = np.reshape(boards.transpose(), (nrows, ncols))

    for idx, row in enumerate(_boards):
        if all(i in draw for i in row):
            col_win_idx.append(idx)

    return row_win_idx, col_win_idx

drawn = []
winning_boards = []

for idx, i in enumerate(draw):
    drawn.append(i)

    row_win_idx, col_win_idx = check_bingo(boards, drawn)

    if row_win_idx:
        for i in row_win_idx:
            board_idx = int(i/5)
            if board_idx not in winning_boards:
                winning_boards.append(board_idx)

    if col_win_idx:
        for i in col_win_idx:
            board_idx = int(i%100)
            if board_idx not in winning_boards:
                winning_boards.append(board_idx)

    if len(winning_boards) == 100:
        break

last_board_idx = winning_boards[-1]
last_board = boards[last_board_idx*5:last_board_idx*5 + 5, :].flatten()
unmarked = list(set(last_board) - set(drawn))
sum_unmarked = sum(unmarked)

final_score = sum_unmarked * drawn[-1]

submit(final_score,
    part="b",
    day=4,
    year=2021)









