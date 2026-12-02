import numpy as np
import math

maximal_connections = 1000
# maximal_connections = 10
connections = []
num_coords = 0

def read_input(path):
    coords = []
    line_index = 0
    with open(path) as f:
        lines = f.readlines()
    for line in lines:
        coords.append((line_index, [int(entry) for entry in line.strip("\n").split(",")]))
        line_index += 1
    return coords, line_index


def euclidean_distance(point1, point2):
    return np.sqrt((point1[0] - point2[0])**2 + (point1[1] - point2[1])**2 + (point1[2] - point2[2])**2)

def compute_distances(coords):
    distances = []
    for coord in coords:
        coordinate_index = coord[0]
        coordinate_value = coord[1]
        for other_coord_index in range(coordinate_index + 1, num_coords):
            distances.append((euclidean_distance(coordinate_value, coords[other_coord_index][1]), coordinate_index, other_coord_index))
    print("sorting by ascending distance")
    distances.sort(key=lambda x: x[0])
    return distances


def process_triple(triple, connections):
    new_connection = []
    index_1 = triple[1]
    index_2 = triple[2]
    new_connection = [index_1, index_2]
    index_1_connection = -1
    index_2_connection = -1
    for connection_index, connection in enumerate(connections):
        if index_1 in connection:
            index_1_connection = connection_index
        if index_2 in connection:
            index_2_connection = connection_index
        if index_1_connection != -1 and index_2_connection != -1:
            break
    # now index_1_connection and index_2_connection should both be != -1
    if index_1_connection == index_2_connection and index_1_connection != -1:  # if they are already in the same connection
        return connections, new_connection
    else: # they are in two different connections that need to be merged
        connections[index_1_connection].extend(connections[index_2_connection])
        connections.pop(index_2_connection)
    # print(f"{connections=}")
    # print(f"{new_connection=}")
    return connections, new_connection



def process_all_triples(distances, connections, maximal_connections):
    connection_counter = 0
    final_x_coord_difference = 0
    new_connection_pair = []
    for distance_index, distance in enumerate(distances):
        print(f"{distance_index=}")
        # print(f"{distance=}")
        print(f"{connection_counter=}")
        print(f"{len(connections)=}")
        if (len(connections) > 1):
            print(f"entering if condition")
            connections, new_connection_pair = process_triple(distance, connections)
            print(f"{connections=}")
            print(f"{new_connection_pair=}")
            # connection_counter += int(new_connection)
            connection_counter += 1  # even when the two indices are within the same connection we count that as one connection made
            # print(f"{connections=}")
            print("\n")
        else:
            break
    print(f"{new_connection_pair=}, after loop")
    node_1_index = [index for index in range(len(coordinates)) if coordinates[index][0] == new_connection_pair[0]][0]
    node_2_index = [index for index in range(len(coordinates)) if coordinates[index][0] == new_connection_pair[1]][0]
    print(f"{coordinates[node_1_index]=}")
    print(f"{coordinates[node_2_index]=}")
    print(f"{node_1_index=}")
    print(f"{node_2_index=}")
    final_connection_node_1 = coordinates[node_1_index][1]
    final_connection_node_2 = coordinates[node_2_index][1]
    final_x_coord_difference = final_connection_node_1[0] * final_connection_node_2[0]
    return connections, final_x_coord_difference




def compute_final_score(connections):
    score = 0
    connection_lengths = sorted([len(conn) for conn in connections], reverse=True)
    print(f"{connection_lengths=}")
    score = math.prod(connection_lengths[0:3])
    return score





coordinates, num_coords = read_input("8\d8.txt")
# coordinates, num_coords = read_input("8\d8t1.txt")
print(f"{num_coords=}")
distances = compute_distances(coordinates)
print(f"{coordinates=}")
# print(f"{len(distances)=}")
print(f"{distances=}")
connections = [[idx] for idx in range(num_coords)]  # initially every coordinate is in its own space
connections, final_x_score = process_all_triples(distances, connections, maximal_connections=10)
print(f"{connections=}")
# score = compute_final_score(connections)
# print(f"{score=}")
print(f"{final_x_score=}")
