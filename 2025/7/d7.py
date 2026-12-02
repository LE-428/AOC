import numpy as np

DIRECTIONS = [[1, -1], [1, 0], [1, 1]]  # down left, down center, down right

def read_input(path):
    out_strings = []
    with open(path) as f:
        lines = f.readlines()
    for line in lines:
        out_strings.append(np.asarray(list(line.strip('\n'))))
    out_strings = np.asarray(out_strings)
    print(np.shape(out_strings))
    return out_strings


def process_line(input_board, row_index, split_counter):
    print(f"{row_index=}")
    for column in range(num_cols):
        print(f"{column=}")
        new_lower_center_position = [row_index + DIRECTIONS[1][0], column + DIRECTIONS[1][1]]
        new_lower_left_position = [row_index + DIRECTIONS[0][0], column + DIRECTIONS[0][1]]
        new_lower_right_position = [row_index + DIRECTIONS[2][0], column + DIRECTIONS[2][1]]
        if input_board[row_index, column] == "S" or input_board[row_index, column] == "|":
            if input_board[new_lower_center_position[0], new_lower_center_position[1]] == ".":
                input_board[new_lower_center_position[0], new_lower_center_position[1]]= "|"
            elif input_board[new_lower_center_position[0], new_lower_center_position[1]] == "^":
                input_board[new_lower_left_position[0], new_lower_left_position[1]] = "|"
                input_board[new_lower_right_position[0], new_lower_right_position[1]] = "|"
                split_counter += 1
            print(f"{split_counter=}")
    return input_board, split_counter
            
def process_board(input_board):
    split_counter = 0
    for row in range(num_rows - 1):
        input_board, split_counter = process_line(input_board, row, split_counter)    
    return input_board, split_counter



input_data = read_input("7\d7.txt")
# input_data = read_input("7\d7t1.txt")
print(input_data[1, 0])
board_shape = np.shape(input_data)
num_rows = board_shape[0]
num_cols = board_shape[1]
# print(f"{input_data=}")
output_board, output_split_counter = process_board(input_data)
print(f"{output_board=}")
print(f"{output_split_counter=}")
