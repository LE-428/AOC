import numpy as np


def read_input(path):
    graph_dict = {}
    line_index = 0
    with open(path) as f:
        lines = f.readlines()
    for line in lines:
        nodes = line.strip("\n").split(" ")
        dict_key = nodes[0][:-1]
        graph_dict[dict_key] = set()
        for node in nodes[1:]:
            graph_dict[dict_key].add(node)     
        line_index += 1
    return graph_dict, line_index


def run_graph_search(graph_dict, start_node, end_node, num_nodes):
    """Non-recursive BFS-search on the graph. The maximum depth is the number of nodes, since otherwise we would visit a node two times"""
    successful_path_counter = 0
    paths = [[start_node]]
    for depth_index in range(num_nodes - 1):
        if depth_index < 10:
            print(f"{depth_index=}")
            print(f"{len(paths)=}")
        new_paths = []
        for path in paths:
            # print(f"{path=}")
            path_current_node = path[-1]
            for neighbor in graph_dict[path_current_node]:  # evaluate all the neighbors of the current node in the path
                if neighbor == end_node:  # do not add this path to the new_paths if it is successful
                    successful_path_counter += 1
                elif neighbor not in path:
                    new_paths.append(path + [neighbor])
        paths = new_paths
    return successful_path_counter







# graph_dictionary, num_lines = read_input("11\d11t1.txt")
graph_dictionary, num_lines = read_input("11\d11.txt")
print(f"{graph_dictionary=}")
print(f"{num_lines=}")
result = run_graph_search(graph_dictionary, "you", "out", num_lines)
print(f"{result=}")