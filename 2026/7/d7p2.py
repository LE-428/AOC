import numpy as np
from sympy import symbols, Eq, solve
import sympy as sp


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


def enumerate_points(input):
    point_names = set()
    for index, line in enumerate(input):
        splitted_line = line.split(' ')
        if 'at' in line:
            # print(line)
            point_name = splitted_line[0]
            point_names.add(point_name)
        elif 'from' in line:
            # Tries to resolve points from relative coordinates
            unknown_point_name = splitted_line[0]
            relative_point_name = splitted_line[-1]
            point_names.add(unknown_point_name)
            point_names.add(relative_point_name)
        elif 'between' in line:
            # Tries to find points that lie in between of two known points
            unknown_point_name = splitted_line[0]
            edge_point_name_1 = splitted_line[-1]
            edge_point_name_2 = splitted_line[-3]
            point_names.add(unknown_point_name)
            point_names.add(edge_point_name_1)
            point_names.add(edge_point_name_2)
    point_names_index_dict = {point: 2 * idx for idx, point in enumerate(point_names)}
    return point_names_index_dict


# def setup_linear_system(input):
#     point_names_index_dict = enumerate_points(input)
#     print(f"{point_names_index_dict=}")
#     num_eqs = len(input)
#     num_points = len(point_names_index_dict)
#     b = np.zeros(2 * num_eqs)
#     A = np.zeros(shape=(2 * num_eqs, 2 * num_points))
#     for index, line in enumerate(input):
#         index *= 2
#         splitted_line = line.split(' ')
#         if 'at' in line:
#             # print(line)
#             point_name = splitted_line[0]
#             coordinates = splitted_line[-1].split(',')
#             coordinates = [int(coord) for coord in coordinates]
#             # print(f"{coordinates=}")
#             point_index = point_names_index_dict[point_name]
#             A[index, point_index] = 1
#             A[index + 1, point_index + 1] = 1
#             b[index] = coordinates[0]
#             b[index + 1] = coordinates[1]
#         elif 'from' in line:
#             # Tries to resolve points from relative coordinates
#             point_A = splitted_line[0]
#             point_B = splitted_line[-1]
#             relative_coordinates = splitted_line[2].split(',')  # Hardcode the position of the coordinates within the string
#             relative_coordinates = [int(coord) for coord in relative_coordinates]
#             point_A_index = point_names_index_dict[point_A]
#             point_B_index = point_names_index_dict[point_B]
#             A[index, point_A_index] = 1
#             A[index, point_B_index] = -1
#             b[index] = relative_coordinates[0]
#             A[index + 1, point_A_index] = 1
#             A[index + 1, point_B_index] = -1
#             b[index + 1] = relative_coordinates[1]
#         elif 'between' in line:
#             # Tries to find points that lie in between of two known points
#             point_A = splitted_line[0]
#             point_C = splitted_line[-1]
#             point_D = splitted_line[-3]
#             point_A_index = point_names_index_dict[point_A]
#             point_C_index = point_names_index_dict[point_C]
#             point_D_index = point_names_index_dict[point_D]
#             A[index, point_A_index] = 1
#             A[index, point_C_index] = -0.5
#             A[index, point_D_index] = -0.5
#             A[index + 1, point_A_index] = 1
#             A[index + 1, point_C_index] = -0.5
#             A[index + 1, point_D_index] = -0.5
#     print(f"{np.shape(A)=}")
#     print(f"{np.shape(b)=}")
#     print(f"{A=}")
#     print(f"{b=}")
#     x = np.linalg.solve(A, b)
#     shovel_index = point_names_index_dict['SHOVEL']
#     point_x_index = point_names_index_dict['X']
#     shovel_coords = x[shovel_index:shovel_index + 2]
#     point_x_coords = x[point_x_index:point_x_index + 2]
#     return shovel_coords, point_x_coords



def setup_solve_linear_system(input):
    point_names_index_dict = enumerate_points(input)
    print(f"{point_names_index_dict=}")
    equations = []
    variables = []
    for index, line in enumerate(input):
        index *= 2
        splitted_line = line.split(' ')
        if 'at' in line:
            # print(line)
            point_name = splitted_line[0]
            x_0 = sp.Symbol(f"{point_name}_0")
            x_1 = sp.Symbol(f"{point_name}_1")
            coordinates = splitted_line[-1].split(',')
            coordinates = [int(coord) for coord in coordinates]
            # print(f"{coordinates=}")
            variables.append(x_0)
            variables.append(x_1)
            equations.append(sp.Eq(x_0, coordinates[0]))
            equations.append(sp.Eq(x_1, coordinates[1]))
        elif 'from' in line:
            # Tries to resolve points from relative coordinates
            point_A = splitted_line[0]
            point_B = splitted_line[-1]
            x_A_0 = sp.Symbol(f"{point_A}_0", integer=True)
            x_A_1 = sp.Symbol(f"{point_A}_1")
            x_B_0 = sp.Symbol(f"{point_B}_0")
            x_B_1 = sp.Symbol(f"{point_B}_1")
            variables.append(x_A_0)
            variables.append(x_A_1)
            variables.append(x_B_0)
            variables.append(x_B_1)
            relative_coordinates = splitted_line[2].split(',')  # Hardcode the position of the coordinates within the string
            relative_coordinates = [int(coord) for coord in relative_coordinates]
            equations.append(sp.Eq(x_A_0 - x_B_0, relative_coordinates[0]))
            equations.append(sp.Eq(x_A_1 - x_B_1, relative_coordinates[1]))
        elif 'between' in line:
            # Tries to find points that lie in between of two known points
            point_A = splitted_line[0]
            point_C = splitted_line[-1]
            point_D = splitted_line[-3]
            x_A_0 = sp.Symbol(f"{point_A}_0")
            x_A_1 = sp.Symbol(f"{point_A}_1")
            x_C_0 = sp.Symbol(f"{point_C}_0")
            x_C_1 = sp.Symbol(f"{point_C}_1")
            x_D_0 = sp.Symbol(f"{point_D}_0")
            x_D_1 = sp.Symbol(f"{point_D}_1")
            variables.append(x_A_0)
            variables.append(x_A_1)
            variables.append(x_C_0)
            variables.append(x_C_1)
            variables.append(x_D_0)
            variables.append(x_D_1)
            equations.append(sp.Eq(x_A_0 - 0.5 * x_C_0 - 0.5 * x_D_0, 0))
            equations.append(sp.Eq(x_A_1 - 0.5 * x_C_1 - 0.5 * x_D_1, 0))
    
    variables = list(set(variables))
    print(f"{variables=}")
    solution = sp.solve(equations, variables, dict=True)
    # shovel_index = point_names_index_dict['SHOVEL']
    # point_x_index = point_names_index_dict['X']
    # shovel_coords = x[shovel_index:shovel_index + 2]
    # point_x_coords = x[point_x_index:point_x_index + 2]
    return solution

        

inp = read_input("./2026/7/d7.txt")
# inp = read_input("./2026/7/d7t1.txt")
# inp = read_input("./2026/7/d7t2.txt")
print(f"{inp=}")
print(len(inp))
# point_index_dict = enumerate_points(inp)
# print(point_index_dict)
output = setup_solve_linear_system(inp)
print(output)
# result = search_shovel(inp)
# print(f"{result=}")
