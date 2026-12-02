import numpy as np


def read_input(path):
    out_strings = []
    with open(path) as f:
        lines = f.readlines()
    for line in lines:
        out_strings.append(np.asarray(list(line.strip('\n'))))
    out_strings = np.asarray(out_strings).astype(int)
    print(np.shape(out_strings))
    return out_strings


def find_joltage(battery_bank):
    battery_bank_length = len(battery_bank)
    # print(f"{battery_bank_length=}")
    joltage = 0
    # battery_bank = np.ndarray.astype(int)
    max_digit = np.max(battery_bank)
    max_indices = np.where(battery_bank == max_digit)
    print(f"{max_indices=}")
    print(f"{np.size(max_indices)=}")
    num_max_indices = np.size(max_indices)
    if num_max_indices > 1:
        joltage = 10 * max_digit + max_digit
    elif max_indices[0] == battery_bank_length - 1:
        left_max = np.max(battery_bank[0:battery_bank_length - 1])
        joltage = 10 * left_max + max_digit
    elif max_indices[0] == 0:
        right_max = np.max(battery_bank[1:battery_bank_length])
        joltage = 10 * max_digit + right_max
    else:
        middle = int(max_indices[0])
        left_max = np.max(battery_bank[0:middle])
        right_max = np.max(battery_bank[middle + 1:battery_bank_length])
        # print(f"{battery_bank[0:battery_bank_length - 1]=}")
        # print(f"{battery_bank[1:battery_bank_length]=}")
        joltage = np.max([10 * left_max + max_digit, 10 * max_digit + right_max])
    return joltage

input_data = read_input("3\\d3.txt")
# input_data = read_input("3\\d3t1.txt")
total_joltage = 0
# print(input_data)
for row in input_data:
    # print(f"{row=}")
    total_joltage += find_joltage(row)
print(f"{total_joltage=}")