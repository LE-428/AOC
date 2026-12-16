import numpy as np

def read_input(path):
    out_strings = []
    with open(path) as f:
        lines = f.readlines()
    for line in lines:
        out_strings.append(np.asarray(int(line.strip('\n'))))
        # print(out_strings[-1])
    out_strings = np.asarray(out_strings)
    print(np.shape(out_strings))
    return out_strings

def find_three_most_commond_ids(input_list):
    counter_dict = {}
    ids_sorted = []
    for entry in input_list:
        counter_dict[entry] = counter_dict.get(entry, 0) + 1
    # Source - https://stackoverflow.com/a/674522
    # Posted by vartec, modified by community. See post 'Timeline' for change history
    # Retrieved 2026-12-01, License - CC BY-SA 2.5
    for id, ocurrence in sorted(counter_dict.items(), key=lambda x: x[1], reverse=True):
        ids_sorted.append(id)
    return ids_sorted[:3]

def find_three_least_commond_ids(input_list):
    counter_dict = {}
    ids_sorted = []
    for entry in input_list:
        counter_dict[entry] = counter_dict.get(entry, 0) + 1
    # Source - https://stackoverflow.com/a/674522
    # Posted by vartec, modified by community. See post 'Timeline' for change history
    # Retrieved 2026-12-01, License - CC BY-SA 2.5
    for id, ocurrence in sorted(counter_dict.items(), key=lambda x: x[1], reverse=False):
        ids_sorted.append(id)
    return ids_sorted[:3]

def multiply_most_common_ids(ids_sorted):
    res = 1
    for id in ids_sorted:
        res *= id
    # res = np.multiply.reduce(ids_sorted)  # Alternative
    return res


inp = read_input("./2026/1/d1t1.txt")
# inp = read_input("./2026/1/d1.txt")
print(f"{inp=}")
# most_commond_ids = find_three_most_commond_ids(inp)
# result = multiply_most_common_ids(most_commond_ids) 
least_commond_ids = find_three_least_commond_ids(inp)
result = multiply_most_common_ids(least_commond_ids) 
print(f"{result=}")