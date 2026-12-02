import numpy as np

DIRECTIONS = [[-1, 0], [0, 1], [1, 0], [0, -1],  # up, right, down, left
              [-1, 1], [1, 1], [1, -1], [-1, -1]]    # diagonal
DIRECTION_SYMBOLS = ["^", ">", "v", "<"]


def read_input(path):
    out_strings = []
    with open(path) as f:
        lines = f.readlines()
    for line in lines:
        out_strings.append(np.asarray(list(line.strip('\n'))))
        # print(out_strings[-1])
    out_strings = np.asarray(out_strings)
    print(np.shape(out_strings))
    return out_strings


def check_board(input_board):
    total_score = 0
    copy_board = np.copy(input_board)
    num_rows = np.shape(input_board)[0]
    num_cols = np.shape(input_board)[1]
    for i in range(num_rows):
        for j in range(num_cols):
            score_increment, copy_board = check_position(input_board, copy_board, i, j)
            total_score += score_increment
    print(copy_board)
    return total_score, copy_board


def check_position(input_board, canvas_board, row, col):
    if input_board[row][col] == ".":
        return 0, canvas_board
    board_shape = np.shape(input_board)
    roll_counter  = 0
    for direction in DIRECTIONS:
        new_row = row + direction[0]
        new_col = col + direction[1]
        if board_shape[0] - 1 < new_row or new_row < 0 or board_shape[1] - 1 < new_col or new_col < 0:
            continue
        if input_board[new_row][new_col] == "@":
            roll_counter += 1
    if roll_counter <= 3:
        canvas_board[row][col] = "."  # was "x" for part 1, but we want to remove the accessible rolls
        return 1, canvas_board
    else:
        return 0, canvas_board


def check_board_recursively(input_board):
    total_score = 0
    score_increment = 1
    copy_board = np.copy(input_board)
    while(score_increment > 0):
        score_increment, copy_board = check_board(copy_board)
        total_score += score_increment
    print(copy_board)
    return total_score
    

        


store_map = read_input("4\d4.txt")
# store_map = read_input("4\d4t1.txt")
print(f"{store_map=}")
map_shape = np.shape(store_map)
print(f"{map_shape=}")
final_score = check_board_recursively(store_map)
print(f"{final_score=}")