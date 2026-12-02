import numpy as np
import math

def read_input(path):
    with open(path) as f:
        return np.array([list(line.strip('\n')) for line in f.readlines()])


def get_operators(math_map):
    blank_colum_indices = []
    operators = []
    for column_index, op in enumerate(math_map[-1, :]):
        if op in ['*', '+']:
            operators.append(op)
            blank_colum_indices.append(column_index - 1)
    blank_colum_indices = blank_colum_indices[1:]
    print(f"{len(operators)=}")
    print(f"{len(blank_colum_indices)=}")
    return operators, blank_colum_indices


def process_math_block(operator, math_block):
    math_block_shape = np.shape(math_block)
    print(f"{math_block_shape=}")
    num_rows = math_block_shape[0] - 1
    num_colums = math_block_shape[1]
    operands = []
    for column in range(num_colums):
        operand = []
        for row in range(num_rows):
            entry = math_block[row, column]
            if entry != ' ':
                operand.append(entry)
        # print(f"{operand=}")
        operands.append(int("".join(operand)))
    result = 0
    if operator == "+":
        result = sum(operands)
    else:  # operator == "*"
        result = math.prod(operands)
    return result


def process_all_math_blocks(math_map, operators, blank_column_indices):
    math_map_shape = np.shape(math_map)
    total_score = 0
    for index, operator in enumerate(operators):
        if index == 0:
            left_column_index = 0
        else:
            left_column_index = blank_column_indices[index - 1] + 1
        if index == len(operators) - 1:
            right_column_index = math_map_shape[1]  # number of columns
        else:
            right_column_index = blank_column_indices[index]
        math_block = math_map[:,left_column_index:right_column_index]
        print(f"{math_block=}")
        total_score += process_math_block(operator=operator, math_block=math_block)
    return total_score




math_map = read_input("6\d6.txt")
# math_map = read_input("6\d6t1.txt")
print(f"{math_map=}")
operators, blank_column_indices = get_operators(math_map=math_map)
print(f"{operators=}")
print(f"{blank_column_indices=}")
final_score = process_all_math_blocks(math_map, operators, blank_column_indices)
print(f"{final_score=}")