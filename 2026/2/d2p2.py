from numpy import printoptions
import numpy as np
from collections import Counter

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


def rearrange_input(sign_seq, instructions_list):
    # We rearrange so that the gap when changing the colors is always as big as possible
    # That means we search for the new color right behind the current one in the sequence
    def left_shift_string(input_string):
        output_string = input_string[1:] + input_string[0]
        return output_string
    waypoint_counter = Counter(list(instructions_list))
    new_instructions = ""
    for waypoint_col in np.flip(list(left_shift_string(sign_seq))):
        new_instructions += waypoint_counter[waypoint_col] * waypoint_col
    return new_instructions




inp = read_input("./2026/2/d2.txt")
# inp = "obbvb"
# inp = "roygbv"
# inp = "vbgyor"
# inp = "vvvvvv"
# inp = "rybryb"
# inp = "vrvbvg"
# inp = "groovyyoyo"
# inp = "roygbvroygbvroygbv"
print(f"{inp=}")
sign_seq = "roygbv"
rearranged_inp = rearrange_input(sign_seq, inp)
print(f"{rearranged_inp=}")
rearranged_result = travel_waypoints('r', sign_seq, rearranged_inp)
print(f"{rearranged_result=}")
