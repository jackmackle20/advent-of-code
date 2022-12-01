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
    row_win_idx = None
    col_win_idx = None
    row_win = None
    col_win = None 
    
    for idx, row in enumerate(boards):
        if all(i in draw for i in row):
            row_win_idx = idx
            row_win = True

    _boards = np.reshape(boards.transpose(), (nrows, ncols))

    for idx, row in enumerate(_boards):
        if all(i in draw for i in row):
            col_win_idx = idx
            col_win = True

    return row_win, col_win, row_win_idx, col_win_idx
        

drawn = []
win = None
win_type = None
win_idx = None

for idx, i in enumerate(draw):
    drawn.append(i)
    row_win, col_win, row_win_idx, col_win_idx = check_bingo(boards, drawn)

    if row_win == True:
        win = True 
        win_type = "row"
        win_idx = row_win_idx
    
    if col_win == True:
        win = True 
        win_type = "col"
        win_idx = col_win_idx

    if win == True:
        break

def winning_board(win_type, win_idx):
    if win_type == "col":
        board_num = win_idx % 100
        starting_row = board_num * 5
        board = boards[starting_row: starting_row + 5, :]
    
    if win_type == "row":
        board_num = int(win_idx / 5)
        starting_row = board_num * 5
        board = boards[starting_row: starting_row + 5, :]
    
    return board

board = winning_board(win_type, win_idx).flatten()
unmarked = list(set(board) - set(drawn))
sum_unmarked = sum(unmarked)

final_score = sum_unmarked * drawn[-1]

submit(final_score,
    part="a",
    day=4,
    year=2021)


