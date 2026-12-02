import numpy as np

def read_input(path):
    number_ranges = []
    range_index = 0
    with open(path) as f:
        lines = f.readlines()
    for line in lines:
        raw_ranges = line.split(",")
        for raw_range in raw_ranges:
            left_limit, right_limit = raw_range.split("-")
            number_ranges.append((int(left_limit), int(right_limit)))
            range_index += 1
    return number_ranges, range_index

def process_range(number_range):

    def check_subword(prefix, subword):
        joined_prefix = "".join(prefix)
        joined_subword = "".join(subword)
        subword_length = len(subword)
        prefix_length = len(prefix)
        if subword_length % prefix_length != 0:
            return False
        subword_size = subword_length // prefix_length
        for index in range(subword_size):
            if joined_subword[index * prefix_length:(index + 1) * prefix_length] != joined_prefix:
                return False
        return True

    total_number_sum = 0

    for number in range(number_range[0], number_range[1] + 1):
        # if number == 111:
        #     print("hi")
        num_as_string = str(number)
        longest_part = []
        for index, digit in enumerate(list(num_as_string)):
            if len(longest_part) == 0:
                longest_part.append(digit)
                continue
            elif digit != longest_part[0]:
                longest_part.append(digit)
                continue
            else:
                if check_subword(longest_part, num_as_string[index:]):
                    total_number_sum += number
                    # print(f"{number=}")
                    break
                else:
                    longest_part.append(digit)
                    continue
    return total_number_sum


def process_all_number_ranges(number_ranges):
    total_ranges = 0
    for number_range in number_ranges:
        total_ranges += process_range(number_range)
    return total_ranges


number_ranges, total_ranges = read_input("2\d2.txt")
# number_ranges, total_ranges = read_input("2\d2t1.txt")
print(f"{number_ranges=}")
print(f"{total_ranges=}")
result = process_all_number_ranges(number_ranges)
print(f"{result=}")