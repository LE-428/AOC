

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


def update_accumulator(operation, current_value):
    splitted_operation = operation.split(' ')
    addition_bool = splitted_operation[3] == '+'
    if addition_bool:
        scalar = int(splitted_operation[4])
    else:
        scalar = int(splitted_operation[2])
    if 'if' in splitted_operation:
        comparison_value = int(splitted_operation[-1])
        less_than_bool = splitted_operation[-2] == '<'
        if less_than_bool:
            if current_value >= comparison_value:
                return current_value
        else:
            if current_value <= comparison_value:
                return current_value
    if addition_bool:
        return current_value + scalar
    else:
        return scalar - current_value

    
def locate_item(input):
    current_value = 2026
    for line in input:
        current_value = update_accumulator(line, current_value)
    return current_value

inp = read_input("./2026/11/d11.txt")
# inp = read_input("./2026/11/d11t1.txt")
print(f"{inp=}")
result = locate_item(inp)
print(f"{result=}")