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

def generate_password_from_seed(input):
    seed_string = input[0]
    final_password_start_index_one_based = int(input[1])
    final_password_length = int(input[2])
    current_password = seed_string
    step_counter = 1
    while(len(current_password) < final_password_start_index_one_based + final_password_length):
        current_password = extend_password(N=step_counter, current_password=current_password)
        step_counter += 1
    print(f"{current_password=}")
    final_password = current_password[final_password_start_index_one_based - 1 : final_password_start_index_one_based - 1 + final_password_length]
    return final_password






inp = read_input("./2026/8/d8.txt")
# inp = read_input("./2026/8/d8t1.txt")
print(f"{inp=}")
result = generate_password_from_seed(inp)
print(f"{result=}")