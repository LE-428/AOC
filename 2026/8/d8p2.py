import numpy as np

def read_input(path):
    out_strings = []
    with open(path) as f:
        lines = f.readlines()
    for line in lines:
        out_strings.append(line.strip('\n').split(' ')[-1])
        # print(out_strings[-1])
    # out_strings = np.asarray(out_strings)
    # print(np.shape(out_strings))
    return out_strings

def extend_password(N, current_password):
    curr_pw_substring = current_password[N-1 : 2 * N - 1]
    new_password = current_password + curr_pw_substring[::-1]  # Append the inverted substring
    return new_password

def generate_password_from_seed(seed_string, final_password_start_index_one_based, final_password_length):
    # seed_string = input[0]
    # final_password_start_index_one_based = int(input[1])
    # final_password_length = int(input[2])
    current_password = seed_string
    step_counter = 1
    while(len(current_password) < final_password_start_index_one_based + final_password_length):
        current_password = extend_password(N=step_counter, current_password=current_password)
        step_counter += 1
    print(f"{current_password=}")
    final_password = current_password[final_password_start_index_one_based - 1 : final_password_start_index_one_based - 1 + final_password_length]
    return final_password

def get_previous_interval(seed_string, start_index_one_based, end_index_one_based):
    """Find the previous interval where the searched password occurred before. 
    Search for the N at which the relevant section is copied to the end of the string. 
    We know from which position on the string is copied (from the Nth position on, one-based, for the next N characters).
    The string is flipped, therefore we flip the computed interval boundaries.
    This procedure can be applied iteratively, every two flips, the password will be in the correct order.
    After the start_index is small enough, one can use the code from part 1 to search for the password.
    This only works if the searched password lies completely between two steps (i.e. it is generated during one appending operation).
    The distance between l(N) and N will grow proportionally to N.
    If start_index is 1e14, then after one step we are at 1e7, after another one at 1e4, which is easily computable with part 1."""
    def get_password_length_at_step_N(N, seed_string):
        """Formula for the length of the password after the Nth step.
        l(0) = len(seed_string).
        l(N) = l(N-1) + N.
        l(2) = len(seed_string) + 1 + 2."""
        result = len(seed_string) + (N * (N + 1)) / 2
        return int(result)
    # Find the N at which the searched interval is appended to the password
    N = 0
    while get_password_length_at_step_N(N, seed_string) < start_index_one_based:
        N += 1
    previous_length = get_password_length_at_step_N(N-1, seed_string)
    afterwards_length = get_password_length_at_step_N(N, seed_string)
    print(f"{start_index_one_based=}")
    print(f"{previous_length=}")
    print(f"{afterwards_length=}")
    print(f"{end_index_one_based=}")
    end_tilde = afterwards_length - end_index_one_based + N + 1
    # Non-inclusive interval, the last index of start_tilde is not contained in the searched password
    # Check with the following example (line 78): print(get_previous_interval(inp[0], int(inp[1]) + 1, int(inp[1]) + 1 + int(inp[2])))
    start_tilde = previous_length - start_index_one_based + (2*N - 1) + 2  
    return end_tilde, start_tilde


def map_password_location_backwards(input):
    seed_string = input[0]
    final_password_start_index_one_based = int(input[1]) + 100000000000000
    # final_password_start_index_one_based = int(input[1])
    final_password_length = int(input[2])
    start, end = final_password_start_index_one_based, final_password_start_index_one_based + final_password_length
    for map_index in range(2):
        start, end = get_previous_interval(seed_string, start, end)
    final_password = generate_password_from_seed(seed_string, start, final_password_length)
    return final_password
    




inp = read_input("./2026/8/d8.txt")
# inp = read_input("./2026/8/d8t1.txt")
print(f"{inp=}")
# print(get_previous_interval(inp[0], int(inp[1]) + 1, int(inp[1]) + 1 + int(inp[2])))
result = map_password_location_backwards(inp)
# result = generate_password_from_seed(inp)
print(f"{result=}")
