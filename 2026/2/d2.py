from numpy import printoptions
import numpy as np

def read_input(path):
    out_string = ""
    with open(path) as f:
        lines = f.readlines()
    for line in lines:
        out_string += line.strip('\n')
        # print(out_strings[-1])
    # print(np.shape(out_string))
    return out_string

def count_steps(current_sign, next_sign, sign_seq):
    num_signs = len(sign_seq)
    current_idx = sign_seq.index(current_sign)
    next_idx = sign_seq.index(next_sign)
    if current_idx == next_idx:
        step_count = num_signs
    elif current_idx < next_idx:
        step_count = next_idx - current_idx
    else:
        # print("weird case")
        # print(f"{next_idx=}")
        # print(f"{current_idx=}")
        step_count = (num_signs - (current_idx + 1)) + next_idx + 1
        # print(f"{step_count=}")
    return step_count

def travel_waypoints(start_sign, sign_seq, instructions_list):
    distance_traveled = 0
    current_sign = start_sign
    for next_sign in list(instructions_list):
        added_steps = count_steps(current_sign, next_sign, sign_seq)
        distance_traveled += added_steps
        # print(added_steps)
        current_sign = next_sign
    return distance_traveled


inp = read_input("./2026/2/d2.txt")
# inp = "obbvb"
# inp = "roygbv"
# inp = "vbgyor"
# inp = "vvvvvv"
print(f"{inp=}")
sign_seq = "roygbv"
result = travel_waypoints('r', sign_seq, inp)
print(f"{result=}")