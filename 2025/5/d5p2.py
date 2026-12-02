def read_input(path):
    rules = []
    line_index = 0
    with open(path) as f:
        lines = f.readlines()
    for line in lines:
        if "-" in line:
            rules.append([int(entry) for entry in line.strip("\n").split("-")])
            line_index += 1
    return rules, line_index


def count_numbers_in_ranges(number_ranges):
    total_numbers = 0
    for number_range in number_ranges:
        total_numbers += number_range[1] - number_range[0] + 1
    return total_numbers


def merge_number_ranges(number_ranges):
    new_merges = 1
    num_ranges = len(number_ranges)
    merged_indices = set()
    while new_merges > 0:
        print(f"{new_merges=}")
        new_merges = 0
        for index, number_range in enumerate(number_ranges):
            left_end = number_range[0]
            right_end = number_range[1]
            for candidate_index, candidate_number_range in enumerate(number_ranges[index + 1:]):
                candidate_index += index + 1
                cand_left_end = candidate_number_range[0]
                cand_right_end = candidate_number_range[1]
                if right_end <= cand_right_end and left_end >= cand_left_end:
                    merged_indices.add(index)
                    new_merges += 1
                elif right_end <= cand_right_end and right_end >= cand_left_end and left_end < cand_left_end:
                    number_ranges[candidate_index] = [left_end, cand_right_end]
                    merged_indices.add(index)
                    new_merges += 1
                elif left_end >= cand_left_end and left_end <= cand_right_end and right_end > cand_right_end:
                    number_ranges[candidate_index] = [cand_left_end, right_end]
                    merged_indices.add(index)
                    new_merges += 1
                elif left_end < cand_left_end and right_end > cand_right_end:
                    number_ranges[candidate_index] = number_range
                    merged_indices.add(index)
                    new_merges += 1
        number_ranges = [number_ranges[i] for i in range(num_ranges) if i not in merged_indices]
        num_ranges = len(number_ranges)
        print(f"{num_ranges=}")
        merged_indices = set()
    return number_ranges

                    




number_ranges, num_lines = read_input("5\d5.txt")
# number_ranges, num_lines = read_input("5\d5t1.txt")
print(f"{number_ranges=}")
print(f"{num_lines=}")
combined_number_ranges = merge_number_ranges(number_ranges=number_ranges)
print(f"{combined_number_ranges=}")
result = count_numbers_in_ranges(combined_number_ranges)
print(f"{result=}")