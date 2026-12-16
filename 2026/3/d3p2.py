import numpy as np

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

# def check_square(current_row, current_column, edge_length, input_board):
#     # board_size = input_board.shape()
#     if input_board[current_row + edge_length, current_column] != '#':
#         return False
#     elif input_board[current_row + edge_length, current_column + edge_length] != '#':
#         return False
#     elif input_board[current_row, current_column + edge_length] != '#':
#         return False
#     return True 
 
def check_square(current_row, current_column, dx, dy, input_board, board_size):
    # board_size = input_board.shape()
    if current_column + dx >= board_size[1] or \
        current_row + dx + dy >= board_size[0] or \
            current_row + dy >= board_size[0] or \
                current_row + dx >= board_size[0] or \
                    current_column - dy < 0 or \
                        current_column + dx - dy >= board_size[1] or \
                            current_column + dx - dy < 0:
        return False
    upper_right = [current_row + dy, current_column + dx]
    lower_right = [current_row + dy + dx, current_column + dx - dy]
    lower_left = [current_row + dy + dx - dy, current_column + dx - dy - dx]
    if input_board[upper_right[0], upper_right[1]] != '#':
        return False
    elif input_board[lower_right[0], lower_right[1]] != '#':
        return False
    elif input_board[lower_left[0], lower_left[1]] != '#':
        return False
    # Build an empty board with the detected square
    # border_tile = np.array(['.'])
    # square = np.tile(border_tile, (board_size[0], board_size[1]))
    # square[current_row, current_column] = 'F'
    # square[upper_right[0], upper_right[1]] = '7'
    # square[lower_right[0], lower_right[1]] = 'J'
    # square[lower_left[0], lower_left[1]] = 'L'
    # print(f"detected square: \n{square}")
    return True 

def search_squares(input_board):
    # print(type(input_board))
    board_size = np.shape(input_board)
    sum_squares = 0
    for row in range(board_size[0]):
        for col in range(board_size[1]):
            if input_board[row, col] != '#':
                continue
            for edge_length in range(1, np.min([board_size[0] - row + board_size[1] - col - 2, board_size[0]])):
                for dx in range(1, edge_length + 1):
                    # for dy in range(0, edge_length + 1 - dx):
                    dy = edge_length - dx
                    sum_squares += check_square(row, col, dx, dy, input_board, board_size)
    return sum_squares




inp = read_input("./2026/3/d3.txt")
# inp = read_input("./2026/3/d3t1.txt")
# inp = read_input("./2026/3/d3t2.txt")
# inp = read_input("./2026/3/d3t3.txt")
# inp = read_input("./2026/3/d3t4.txt")
# inp = read_input("./2026/3/d3t5.txt")
# inp = read_input("./2026/3/d3t6.txt")
# inp = read_input("./2026/3/d3t7.txt")
# inp = read_input("./2026/3/d3t8.txt")
# inp = read_input("./2026/3/d3t9.txt")
print(f"{inp=}")
result = search_squares(inp)
print(f"{result=}")
