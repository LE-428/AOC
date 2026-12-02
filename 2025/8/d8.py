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
    made_new_connection = False
    index_1 = triple[1]
    index_2 = triple[2]
    index_1_connection = -1
    index_2_connection = -1
    for connection_index, connection in enumerate(connections):
        if index_1 in connection:
            index_1_connection = connection_index
        if index_2 in connection:
            index_2_connection = connection_index
        if index_1_connection != -1 and index_2_connection != -1:
            break
    if index_1_connection == index_2_connection and index_1_connection != -1:
        return connections, made_new_connection
    elif index_1_connection == -1 and index_2_connection == -1:
        connections.append([index_1, index_2])
    elif index_1_connection == -1:
        connections[index_2_connection].append(index_1)
    elif index_2_connection == -1:
        connections[index_1_connection].append(index_2)
    else: # they are in two different connections that need to be merged
        connections[index_1_connection].extend(connections[index_2_connection])
        connections.pop(index_2_connection)
    made_new_connection = True
    return connections, made_new_connection



def process_all_triples(distances, connections, maximal_connections):
    connection_counter = 0
    for distance in distances:
        # print(f"{distance=}")
        print(f"{connection_counter=}")
        new_connection = False
        if connection_counter < maximal_connections:
            connections, new_connection = process_triple(distance, connections)
            # connection_counter += int(new_connection)
            connection_counter += 1  # even when the two indices are within the same connection we count that as one connection made
            # print(f"{connections=}")
            print("\n")
        else:
            break
    return connections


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
# print(f"{coordinates=}")
# print(f"{len(distances)=}")
# print(f"{distances=}")
connections = process_all_triples(distances, connections, maximal_connections=maximal_connections)
print(f"{connections=}")
score = compute_final_score(connections)
print(f"{score=}")