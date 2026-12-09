import numpy as np


def read_input(path):
    out_strings = []
    with open(path) as f:
        lines = f.readlines()
    for line in lines:
        out_strings.append(np.asarray(list(line.strip('\n'))))
        # print(out_strings[-1])
    out_strings = np.asarray(out_strings)
    out_shape = np.shape(out_strings)
    border_tile = np.array(['#'])
    vert_border = np.tile(border_tile, (out_shape[0], 1))
    horiz_border = np.tile(border_tile, (1, out_shape[1] + 2))
    out_strings = np.hstack((vert_border, out_strings, vert_border))
    out_strings = np.vstack((horiz_border, out_strings, horiz_border))
    print(np.shape(out_strings))
    return out_strings


def compute_microseconds(board):
    # Calculate the final costs after the board is finished
    base_secs = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
    board_shape = np.shape(board)
    total_time = 0
    for row in range(1, board_shape[0]):
        for col in range(1, board_shape[1]):
            tile_type = board[row, col]
            if tile_type not in base_secs.keys():
                continue
            base_cost = base_secs[tile_type]
            multiplier = 1 + (row - 1) * 1 + (col - 1) * 1000
            total_time += multiplier * base_cost
    return total_time
            

def check_tile(board, row, col):
    # Check the 4 neighboring tiles and if possible place the tile
    left = board[row, col - 1]
    right = board[row, col + 1]
    upper = board[row - 1, col]
    lower = board[row + 1, col]
    upper_pass = ['|', 'F', '7']
    lower_pass = ['|', 'L', 'J']
    left_pass = ['-', 'L', 'F']
    right_pass = ['-', 'J', '7']
    upper_block = ['#', '-', 'L', 'J']
    lower_block = ['#', '-', 'F', '7']
    left_block = ['#', '|', 'J', '7']
    right_block = ['#', '|', 'L', 'F']
    num_empty_tiles = np.sum([tile == '.' for tile in [upper, lower, left, right]])
    if num_empty_tiles >= 3:
        return np.copy(board), False
    if upper in upper_block and left in left_block:
        board[row, col] = 'F'
    if upper in upper_block and right in right_block:
        board[row, col] = '7'
    if lower in lower_block and left in left_block:
        board[row, col] = 'L'
    if lower in lower_block and right in right_block:
        board[row, col] = 'J'
    if left in left_block and right in right_block:
        board[row, col] = '|'
    if upper in upper_block and lower in lower_block:
        board[row, col] = '-'
    if upper in upper_pass or lower in lower_pass:
        if upper in upper_pass and lower in lower_pass:
            board[row, col] = '|'
        if (left in left_block and right in right_block):
            board[row, col] = '|'
    if upper in upper_pass or left in left_pass:
        if upper in upper_pass and left in left_pass:
            board[row, col] = 'J'
        if (right in right_block and lower in lower_block):
            board[row, col] = 'J'
    if upper in upper_pass or right in right_pass:
        if upper in upper_pass and right in right_pass:
            board[row, col] = 'L'
        if (left in left_block and lower in lower_block):
            board[row, col] = 'L'
    if left in left_pass or right in right_pass:
        if left in left_pass and right in right_pass:
            board[row, col] = '-'
        if (upper in upper_block and lower in lower_block):
            board[row, col] = '-'
    if left in left_pass or lower in lower_pass:
        if left in left_pass and lower in lower_pass:
            board[row, col] = '7'
        if (upper in upper_block and right in right_block):
            board[row, col] = '7'
    if right in right_pass or lower in lower_pass:
        if right in right_pass and lower in lower_pass:
            board[row, col] = 'F'
        if (upper in upper_block and left in left_block):
            board[row, col] = 'F'
    # print(board)
    return np.copy(board), board[row, col] != '.'
    

def repair_board(board):
    num_repairs = -1
    board_shape = np.shape(board)
    while (num_repairs != 0):
    # for _ in range(2):
        num_repairs = 0
        for row in range(1, board_shape[0]):
            for col in range(1, board_shape[1]):
                if board[row, col] == '.':
                    board, placement_bool  = check_tile(board, row, col)
                    if placement_bool:
                        num_repairs += 1
        print(board)
        print(num_repairs)
    return board


inp = read_input("./2026/9/d9.txt")
# inp = read_input("./2026/9/d9t1.txt")
# inp = read_input("./2026/9/d9t2.txt")
# inp = read_input("./2026/9/d9t3.txt")
print(f"{inp=}")
result = repair_board(inp)
output = compute_microseconds(result)
print(f"{output=}")