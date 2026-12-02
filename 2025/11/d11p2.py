import numpy as np


def read_input(path):
    graph_dict = {'out': set()}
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

# We need to store a list of visited nodes and count the number of possible ways to reach each node
def run_graph_search(graph_dict, start_node, end_node, num_nodes):
    """Non-recursive BFS-search on the graph. The maximum depth is the number of nodes, since otherwise we would visit a node two times"""
    successful_path_counter = 0
    visited_nodes = {start_node: 1}
    paths = [[start_node]]
    new_paths = [-1]
    # print(f"{num_nodes=}")
    # for depth_index in range(num_nodes - 1):
    iteration_index = 0
    while len(new_paths) > 0:
        iteration_index += 1
        print(f"{iteration_index=}")
        # print(f"{depth_index=}")
        # if depth_index < 1000:
        #     print(f"{depth_index=}")
        #     print(f"{len(paths)=}")
        new_paths = []
        for path in paths:
            # print(f"{path=}")
            path_current_node = path[-1]
            for neighbor in graph_dict[path_current_node]:  # evaluate all the neighbors of the current node in the path
                if neighbor in path:
                    continue
                if neighbor in visited_nodes.keys():
                    # visited_nodes[neighbor] += visited_nodes[path_current_node]
                    visited_nodes[neighbor] += [path_current_node]
                    continue
                elif neighbor == end_node:  # do not add this path to the new_paths if it is successful
                    # visited_nodes[neighbor] = visited_nodes[path_current_node]
                    visited_nodes[neighbor] = [path_current_node]
                else:
                    new_paths.append(path + [neighbor])
                    # visited_nodes[neighbor] = visited_nodes[path_current_node]
                    visited_nodes[neighbor] = [path_current_node]
        print(f"{new_paths=}\n")
        # print(f"{visited_nodes=}")
        paths = new_paths
    print(f"{visited_nodes=}")
    successful_path_counter = visited_nodes[end_node]
    print(f"{successful_path_counter=}")
    return visited_nodes


def solve_node_dictionary(node_dictionary, end_node):
    for dict_key, dict_val in node_dictionary.items():
        if dict_val == 1:
            start_node = dict_key
            break
    new_substitutions = 1
    node_dictionary.pop(start_node)
    subst_dict = {start_node: 1}
    while new_substitutions > 0:
        new_substitutions = 0
        # we go through every value array of all the nodes
        for node_val in node_dictionary.values():
            # we iterate over all nodes that have a value assigned to it
            for subst_key, subst_val in subst_dict.items():
                # if isinstance(subst_val, int):
                # indices = np.where(np.array(node_val) == subst_key)
                indices = [idx for idx in range(len(node_val)) if node_val[idx] == subst_key]
                # print(f"{indices=}")
                for idx in indices:
                    # print(f"{idx=}")
                    node_val[int(idx)] = subst_val
                if len(indices) > 0:
                    new_substitutions += 1
        # now we remove all array from the node_dict that have only integer entries (fully substituted), we sum up and add the pair to the node_dictionary
        to_be_removed_keys = []
        for node_key, node_val in node_dictionary.items():
            if all(isinstance(element, int) for element in node_val):
                new_subst_val = sum(node_val)
                to_be_removed_keys.append(node_key)
                subst_dict[node_key] = new_subst_val
        for to_be_removed_key in to_be_removed_keys:
                node_dictionary.pop(to_be_removed_key)
        print(f"{new_substitutions=}")
    print(f"{subst_dict=}")
    return subst_dict[end_node]

            
                

    


def run_dfs_search(graph_dict, start_node, end_node, current_path=None, total_score=0, depth=0):
    global global_result_counter
    if current_path is None:
        current_path = [start_node]
    current_node = current_path[-1]
    # print(f"{depth=}")
    if current_node == end_node:
        if 'fft' in current_path and 'dac' in current_path:
            print(f"{current_path=}")
            global_result_counter += 1
            return 1
        else:
            return 0
    for neighbor in graph_dict[current_node]:
        if neighbor not in current_path:
            new_path = current_path + [neighbor]
            total_score += run_dfs_search(graph_dict, start_node, end_node, current_path=new_path, total_score=total_score, depth=depth + 1)
    if depth == 0:
        print(f"{global_result_counter=}")
    # print(f"{total_score=}")
    return total_score





def run_svr_fft_dca_search(graph_dict, num_nodes):
    total_paths = 0
    # dca_fft_paths = run_graph_search(graph_dict, 'dac', 'fft', num_nodes)
    svr_fft_paths = run_graph_search(graph_dict, 'svr', 'fft', num_nodes)
    fft_dca_paths = run_graph_search(graph_dict, 'fft', 'dac', num_nodes)
    dca_out_paths = run_graph_search(graph_dict, 'dac', 'out', num_nodes)

    svr_fft_score = solve_node_dictionary(svr_fft_paths, 'fft')
    fft_dca_score = solve_node_dictionary(fft_dca_paths, 'dac')
    dca_out_score = solve_node_dictionary(dca_out_paths, 'out')
    total_paths = svr_fft_score * fft_dca_score * dca_out_score
    return total_paths





# graph_dictionary, num_lines = read_input("11\d11t1.txt")
# graph_dictionary, num_lines = read_input("11\d11t2.txt")
graph_dictionary, num_lines = read_input("11\d11.txt")
# graph_dictionary, num_lines = read_input("11\d11t3.txt")
print(f"{graph_dictionary=}")
print(f"{num_lines=}")
# result = run_graph_search(graph_dictionary, "fft", "dac", num_lines)
# print(f"{result=}")
# result = run_graph_search(graph_dictionary, "dac", "fft", num_lines)
result = run_svr_fft_dca_search(graph_dictionary, num_lines)
# global_result_counter = 0
# result = run_dfs_search(graph_dict=graph_dictionary, start_node='svr', end_node='out')
# visited_nodes = run_graph_search(graph_dictionary, "fft", "dac", num_lines)
# final_dict = solve_node_dictionary(visited_nodes, 'dac')
print(f"{result=}")
# print(f"{final_dict=}")