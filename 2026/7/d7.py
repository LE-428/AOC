import numpy as np


def read_input(path):
    out_strings = []
    with open(path) as f:
        lines = f.readlines()
    for line in lines:
        out_strings.append(line.strip('\n'))
        # print(out_strings[-1])
    # out_strings = np.asarray(out_strings)
    # print(np.shape(out_strings))
    return out_strings

def add_known_points(dictionary, input):
    # Run once, removes all lines with explicit coordinates
    new_input = []
    for index, line in enumerate(input):
        if 'at' in line:
            splitted_line = line.split(' ')
            # print(line)
            point_name = splitted_line[0]
            coordinates = splitted_line[-1].split(',')
            dictionary[point_name] = [int(coord) for coord in coordinates]
            # del input[index]
        else:
            new_input.append(line)
    print(new_input)
    return dictionary, new_input


def update_dictionary(dictionary, current_input):
    new_input = []
    for index, line in enumerate(current_input):
        splitted_line = line.split(' ')
        if 'from' in line:
            # Tries to resolve points from relative coordinates
            unknown_point_name = splitted_line[0]
            relative_point_name = splitted_line[-1]
            if relative_point_name in dictionary.keys():
                relative_coordinates = splitted_line[2].split(',')  # Hardcode the position of the coordinates within the string
                relative_coordinates = [int(coord) for coord in relative_coordinates]
                dictionary[unknown_point_name] = [dictionary[relative_point_name][i] + relative_coordinates[i] for i in range(2)]
                # del current_input[index]
            else:
                new_input.append(line)
        elif 'between' in line:
            # Tries to find points that lie in between of two known points
            unknown_point_name = splitted_line[0]
            edge_point_name_1 = splitted_line[-1]
            edge_point_name_2 = splitted_line[-3]
            if edge_point_name_1 in dictionary.keys() and edge_point_name_2 in dictionary.keys():
                coordinates = [(dictionary[edge_point_name_1][i] + dictionary[edge_point_name_2][i]) / 2 for i in range(2)]
                dictionary[unknown_point_name] = [int(coord) for coord in coordinates]
                # del current_input[index]
            else:
                new_input.append(line)
    return dictionary, new_input
        
def search_shovel(input):
    dictionary = {}
    dictionary, input = add_known_points(dictionary, input)
    print(len(input))
    while 'SHOVEL' not in dictionary.keys():
        dictionary, input = update_dictionary(dictionary, input)
        # print(f"{dictionary=}")
        # print(len(f"{input=}"))
        # print(f"{input=}")
    return ",".join([str(int(coord)) for coord in dictionary['SHOVEL']])





inp = read_input("./2026/7/d7.txt")
# inp = read_input("./2026/7/d7t1.txt")
print(f"{inp=}")
print(len(inp))
result = search_shovel(inp)
print(f"{result=}")