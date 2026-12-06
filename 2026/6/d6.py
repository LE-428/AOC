import numpy as np
import networkx as nx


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

def build_graph(input):

    # 4--9--2
    # |  |  |
    # 1--6--5
    # |  |  |
    # 3--8--7

    G = nx.Graph()
    for line in input:
        parse_line(line, graph=G)
    corner_nodes = [node for node, degree in G.degree() if degree == 2]  # Example from above: 3, 2, 4, 7
    first_corner = corner_nodes[0]  # E.g. 3
    corner_to_corner_distances = {other_corner: len(nx.shortest_path(G, first_corner, other_corner)) for other_corner in corner_nodes[1:]}
    print(f"{corner_to_corner_distances=}")
    other_corners_descending_distance = []
    for other_corner, _ in sorted(corner_to_corner_distances.items(), key=lambda x: x[1], reverse=True):
        other_corners_descending_distance.append(other_corner)
    # print(f"{other_corners_descending_distance=}")

    opposite_corner = other_corners_descending_distance[0]  # E.g. 2
    neighbor_corner_1 = other_corners_descending_distance[1]  # E.g. 4
    neighbor_corner_2 = other_corners_descending_distance[2]  # E.g. 7

    first_to_neighbor_1 = nx.shortest_path(G, first_corner, neighbor_corner_1)  # 3 -- 1 -- 4
    opposite_corner_to_neighbor_2 = nx.shortest_path(G, opposite_corner, neighbor_corner_2)  # 2 -- 5 -- 7

    first_to_neighbor_1_middle_node = first_to_neighbor_1[len(first_to_neighbor_1) // 2]  # E.g. 1
    opposite_corner_to_neighbor_2_middle_node = opposite_corner_to_neighbor_2[len(opposite_corner_to_neighbor_2) // 2]  # E.g. 5

    middle_to_middle = nx.shortest_path(G, first_to_neighbor_1_middle_node, opposite_corner_to_neighbor_2_middle_node)  # E.g. 1 -- 6 -- 5
    center_node = middle_to_middle[len(middle_to_middle) // 2]  # E.g. 6


    return center_node

    # This does not work when the graph is to big (get the node with the smallest summed distance to every other node)
    # summed_path_lengths = []
    # return (nx.diameter(G))
    # shortest_paths = dict(nx.all_pairs_all_shortest_paths(G))
    # shortest_paths_lengths = {}
    # for node in list(G.nodes):
    #     shortest_paths_lengths[node] = np.sum([len(path) - 1 for path in shortest_paths[node].values()])
    # for node, _ in sorted(shortest_paths_lengths.items(), key=lambda x: x[1], reverse=False):  # Ascending
    #     summed_path_lengths.append(node)
    # return summed_path_lengths[0]


def parse_line(line, graph):
    start_node, end_nodes_str = line.split('-')
    start_node = int(start_node)
    end_nodes = end_nodes_str.split(',')
    end_nodes = [int(node) for node in end_nodes]
    for node in end_nodes:
        graph.add_node(start_node)  # Does not hurt if it exists already
        graph.add_edge(start_node, node)


inp = read_input("./2026/6/d6.txt")
# inp = read_input("./2026/6/d6t1.txt")
# print(f"{inp=}")
result = build_graph(inp)
print(f"{result=}")