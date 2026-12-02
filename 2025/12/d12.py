SIZES = (7, 7, 7, 6, 5, 7)
# SIZES = (7, 7, 7, 7, 7, 7)


def read_input(path):
    tree_array = []
    line_index = 0
    with open(path) as f:
        lines = f.readlines()
    for line in lines:
        if not "x" in line:
            continue
        else:
            entries = line.strip("\n").split(" ")
            field_size = entries[0][:-1]
            field_size = field_size.split("x")
            field_size = [int(entry) for entry in field_size]
            parcel_counts = [int(entry) for entry in entries[1:]]
            tree_array.append((field_size, parcel_counts))
            line_index += 1
    return tree_array, line_index


def process_board(tree):
    field_size = tree[0]
    parcel_counts = tree[1]
    parcel_sizes = [SIZES[parcel_index] * parcel_counts[parcel_index] for parcel_index in range(len(parcel_counts))]
    field_area = field_size[0] * field_size[1]
    parcel_area = sum(parcel_sizes)
    if parcel_area > field_area:
        return 0
    else:
        return 1 


def process_all_boards(tree_array):
    score = 0
    for tree in tree_array:
        score += process_board(tree)
    return score



tree_array, num_lines = read_input("12\d12.txt")
# tree_array, num_lines = read_input("12\d12t1.txt")
print(f"{tree_array=}")
print(f"{num_lines=}")
total_score = process_all_boards(tree_array)
print(f"{total_score=}")