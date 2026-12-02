import numpy as np

# (0, 0) is in the top corner (row, column)

def read_input(path):
    coords = []
    line_index = 0
    with open(path) as f:
        lines = f.readlines()
    for line in lines:
        coords.append((line_index, [int(entry) for entry in line.strip("\n").split(",")]))
        line_index += 1
    return coords, line_index


def compute_area(coords_1, coords_2):
    x_dim = abs(coords_1[0] - coords_2[0]) + 1
    y_dim = abs(coords_1[1] - coords_2[1]) + 1
    return x_dim * y_dim

def compute_areas(coords):
    areas = []
    for coord in coords:
        coordinate_index = coord[0]
        coordinate_value = coord[1]
        for other_coord_index in range(coordinate_index + 1, num_coords):
            areas.append(compute_area(coordinate_value, coords[other_coord_index][1]))
    print("sorting by ascending distance")
    areas.sort(reverse=True)
    return areas



# coordinates, num_coords = read_input("9\d9.txt")
coordinates, num_coords = read_input("9\d9t1.txt")
print(f"{coordinates=}")
# all_areas = compute_areas(coordinates)
# print(f"{all_areas=}")
# print(f"{all_areas[0]=}")
# print(f"{np.mean(all_areas)=}")