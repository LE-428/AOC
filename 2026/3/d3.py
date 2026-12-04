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

def check_square(current_row, current_column, edge_length, input_board):
    # board_size = input_board.shape()
    if input_board[current_row + edge_length, current_column] != '#':
        return False
    elif input_board[current_row + edge_length, current_column + edge_length] != '#':
        return False
    elif input_board[current_row, current_column + edge_length] != '#':
        return False
    return True 
 
def search_squares(input_board):
    # print(type(input_board))
    board_size = np.shape(input_board)
    sum_squares = 0
    for row in range(board_size[0]):
        for col in range(board_size[1]):
            if input_board[row, col] != '#':
                continue
            for edge_length in range(1, np.min([board_size[0] - row, board_size[1] - col])):
                sum_squares += check_square(row, col, edge_length, input_board)
    return sum_squares




inp = read_input("./2026/3/d3.txt")
# inp = read_input("./2026/3/d3t1.txt")
print(f"{inp=}")
result = search_squares(inp)
print(f"{result=}")