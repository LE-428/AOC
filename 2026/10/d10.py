import numpy as np
DIRECTIONS = [[-1, 0], [0, 1], [1, 0], [0, -1]]  # up, right, down, left


def read_input(path):
    out_strings = []
    out_regions = []
    with open(path) as f:
        lines = f.readlines()
    for line in lines:
        if line == '\n':
            out_regions.append(np.asarray(out_strings))
            out_strings = []
            continue

        # print(line)
        out_strings.append(np.asarray(list(line.strip('\n'))))
    out_regions.append(np.asarray(out_strings))
        # print(out_strings[-1])
    # out_strings = np.asarray(out_strings)
    # out_shape = np.shape(out_strings)
    # border_tile = np.array(['#'])
    # vert_border = np.tile(border_tile, (out_shape[0], 1))
    # horiz_border = np.tile(border_tile, (1, out_shape[1] + 2))
    # out_strings = np.hstack((vert_border, out_strings, vert_border))
    # out_strings = np.vstack((horiz_border, out_strings, horiz_border))
    # print(np.shape(out_strings))
    return out_regions


def transform_region_into_maps(region):
    num_robots = np.sum([tile == '@' for tile in region[1, :]])
    region_shape = np.shape(region)
    map_width = int((region_shape[1] - 1) / num_robots)
    # print(f"{num_robots=}")
    # print(f"{region_shape=}")
    # print(f"{map_width=}")
    maps = []
    border_tile = np.array(['#'])
    vert_border = np.tile(border_tile, (region_shape[0], 1))
    for map_index in range(1, num_robots + 1):
        robot_map = np.hstack((region[:, (map_index - 1) * map_width: map_index * map_width], vert_border))
        maps.append(robot_map)
    return maps


def process_region(region):
    min_steps_per_map = []
    region_maps = transform_region_into_maps(region)
    for map in region_maps:
        min_steps = get_min_steps_in_map(map)
        min_steps_per_map.append(min_steps)
    return np.sum(min_steps_per_map)



def process_all_regions(input):
    region_results = []
    for region in input:
        region_result = process_region(region)
        region_results.append(region_result)
    return np.multiply.reduce(region_results)


def get_min_steps_in_map(map):
    # Keep track of the visited tiles, check 4 directions, append all new found tiles to search_list at new timestep
    # Keep track of number of steps, terminate when 'S' tile is within the new search_list
    # print(f"{map=}")
    seen_tiles = [(1, 1)]
    current_candidates = [(1, 1)]
    new_candidates = []
    distance_traveled = 0
    while len(current_candidates) != 0:
        distance_traveled += 1
        # print(f"{distance_traveled=}")
        for candidate in current_candidates:
            for direction in DIRECTIONS:
                neighbor_tile = (candidate[0] + direction[0], candidate[1] + direction[1])
                if map[neighbor_tile[0], neighbor_tile[1]] != '#' and neighbor_tile not in seen_tiles:
                    seen_tiles.append(neighbor_tile)
                    new_candidates.append(neighbor_tile)
                if map[neighbor_tile[0], neighbor_tile[1]] == 'S':
                    # print("found S")
                    return distance_traveled
        current_candidates = new_candidates
        new_candidates = []
    print("exiting")
        



inp = read_input("./2026/10/d10.txt")
# inp = read_input("./2026/10/d10t1.txt")
# print(f"{inp=}")
print(len(inp))
for map in inp:
    print(np.shape(map))
result = process_all_regions(inp)
print(f"{result=}")