import numpy as np

DIRECTIONS = [[1, -1], [1, 0], [1, 1]]  # down left, down center, down right


def read_input(path):
    out_strings = []
    with open(path) as f:
        for line in f:
            # each entry is a Python string object
            out_strings.append([entry for entry in line.rstrip('\n')])

    out_strings = np.array(out_strings, dtype=object)
    print(out_strings.shape)
    print(f"after parsing: out_strings={out_strings}")
    return out_strings


def process_line(input_board, row_index, split_counter):
    print(f"{row_index=}")
    for column in range(num_cols):
        timeline_count = input_board[row_index, column]
        if timeline_count == "S":
            timeline_count = "1"
        # print(f"{column=}")
        new_lower_center_position = [row_index + DIRECTIONS[1][0], column + DIRECTIONS[1][1]]
        new_lower_left_position = [row_index + DIRECTIONS[0][0], column + DIRECTIONS[0][1]]
        new_lower_right_position = [row_index + DIRECTIONS[2][0], column + DIRECTIONS[2][1]]
        if timeline_count not in ["^", "."]:  # we want to write the number of timelines into the map
            new_lower_center_board_entry = input_board[new_lower_center_position[0], new_lower_center_position[1]]
            if new_lower_center_board_entry == ".":
                input_board[new_lower_center_position[0], new_lower_center_position[1]] = timeline_count
            elif new_lower_center_board_entry != "^":  # instead there is a timeline_count 
                input_board[new_lower_center_position[0], new_lower_center_position[1]] = str(int(new_lower_center_board_entry) + int(timeline_count))
            elif new_lower_center_board_entry == "^":
                new_lower_left_board_entry = input_board[new_lower_left_position[0], new_lower_left_position[1]]
                new_lower_right_board_entry = input_board[new_lower_right_position[0], new_lower_right_position[1]]
                if new_lower_left_board_entry not in ["^", "."]:
                    input_board[new_lower_left_position[0], new_lower_left_position[1]] = str(int(new_lower_left_board_entry) + int(timeline_count))
                else:
                    input_board[new_lower_left_position[0], new_lower_left_position[1]] = timeline_count
                if new_lower_right_board_entry not in ["^", "."]:
                    input_board[new_lower_right_position[0], new_lower_right_position[1]] = str(int(new_lower_right_board_entry) + int(timeline_count))
                else:
                    input_board[new_lower_right_position[0], new_lower_right_position[1]] = timeline_count
                split_counter += 1
            # print(f"{split_counter=}")
    print(f"{input_board[row_index, :]=}")
    return input_board, split_counter
            
def process_board(input_board):
    total_timelines = 0
    for row in range(num_rows - 1):
        input_board, _ = process_line(input_board, row, total_timelines)    
    total_timelines = sum([int(entry) for entry in input_board[-1, :] if entry not in ["^", "."]])
    return input_board, total_timelines



input_data = read_input("7\d7.txt")
# input_data = read_input("7\d7t1.txt")
print(input_data[1, 0])
board_shape = np.shape(input_data)
num_rows = board_shape[0]
num_cols = board_shape[1]
# print(f"{input_data=}")
output_board, output_timelines = process_board(input_data)
print(f"{output_board=}")
print(f"{output_timelines=}")

