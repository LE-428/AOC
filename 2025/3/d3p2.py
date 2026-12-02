import numpy as np


def read_input(path):
    out_strings = []
    with open(path) as f:
        lines = f.readlines()
    for line in lines:
        out_strings.append([int(x) for x in line.strip('\n')])
    # out_strings = np.asarray(out_strings).astype(int)
    # print(np.shape(out_strings))
    return out_strings


def find_joltage(battery_bank, size=12):
    
    def find_left_max(battery_bank, max_value):
        out_index = -1
        for max_value in range(max_value, 0, -1):
            if max_value in battery_bank:
                return battery_bank.index(max_value), max_value

    joltage = []
    max_searched = 9
    while len(joltage) < size:
        # print(f"{joltage=}")
        left_max_index, left_max_found = find_left_max(battery_bank, max_searched)
        max_searched = left_max_found
        if len(battery_bank[left_max_index + 1:]) >= 12 - (len(joltage) + 1):
            joltage.append(max_searched)
            battery_bank = battery_bank[left_max_index + 1:]
            max_searched = 9
        else:
            max_searched -= 1
    # print(f"{joltage=}")
    out_joltage = "".join([str(x) for x in joltage])
    print(out_joltage)
    return int(out_joltage)

input_data = read_input("3\\d3.txt")
# input_data = read_input("3\\d3t1.txt")
print(f"{input_data=}")
total_joltage = 0
# print(input_data)
for row in input_data:
    # print(f"{row=}")
    total_joltage += find_joltage(row, size=12)
    # total_joltage += find_joltage(row, size=2)  # this does not yield the correct result for part 1 apparently
print(f"{total_joltage=}")