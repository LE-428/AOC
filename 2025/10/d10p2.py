import numpy as np
import itertools
from scipy.optimize import LinearConstraint
from scipy.optimize import milp

def read_input(path):
    targets = []
    switches = []
    flips = []
    with open(path) as f:
        lines = f.readlines()
    for line in lines:
        parsed_line = line.strip("\n").split(" ")
        new_target = parsed_line[0]
        parsed_target = [(lambda x: 0 if x == "." else 1)(entry) for entry in list(new_target[1:-1])]
        targets.append(parsed_target)
        target_length = len(parsed_target)
        new_switches = [switch[1:-1].split(",") for switch in parsed_line[1:-1]]
        parsed_switches = [[int(entry) for entry in switch] for switch in new_switches]
        num_switches = len(parsed_switches)
        converted_switches = [[0 for _ in range(target_length)] for _ in range(num_switches)]
        for switch_index, switch in enumerate(parsed_switches):
            for entry_index, entry in enumerate(switch):
                converted_switches[switch_index][entry] = 1
        switches.append(converted_switches)
        # print(f"{parsed_line[-1][1:-1]=}")
        flips.append([int(entry) for entry in parsed_line[-1][1:-1].split(",")])
        # coords.append((line_index, [int(entry) for entry in line.strip("\n").split(",")]))
    return targets, switches, flips


def process_machine(target, switches):
    num_switches = len(switches)
    lst = list(itertools.product([0, 1], repeat=num_switches))
    # print(f"{lst=}")
    switches = [np.asarray(entry) for entry in switches]
    min_switch_counter = 0
    for switch_combination in lst:
        if np.sum(switch_combination) == 0:
            continue
        switch_sum = [switches[i] for i in range(num_switches) if switch_combination[i] == 1]
        # print(f"{switch_sum=}")
        switch_sum = np.sum(switch_sum, axis=0)
        switch_sum = [entry % 2 for entry in switch_sum]
        if target == switch_sum:
            switch_count = switch_combination.count(1)
            # print(f"{switch_count=}")
            if switch_count < min_switch_counter or min_switch_counter == 0:
                min_switch_counter = switch_count
    return min_switch_counter


def minimize_machine(flip, switches):
    # transpose the entries of the switches and stack them next to each other into numpy matrix
    # 
    A = np.vstack(switches).T
    b = np.array(flip)
    c = np.ones_like(A[0,:])
    # print(f"{c=}")
    # print(f"{np.shape(c)=}")
    # print(f"{A=}")
    # print(f"{np.shape(A)=}")
    # print(f"{b=}")
    # print(f"{np.shape(b)=}")
    # print(f"{integrality=}")
    constraints = LinearConstraint(A, b, b)
    result = milp(c=c, constraints=constraints, integrality=c)
    print(f"{A @ result.x=}")
    return int(np.sum(result.x))


def process_all_machines(targets, switches):
    min_switch_counters = []
    for target, switch in zip(targets, switches):
        min_switch_counters.append(process_machine(target, switch))
    return min_switch_counters


def minimize_all_machines(flips, all_switches):
    total_score = 0
    for flip, switches in zip(flips, all_switches):
        total_score += minimize_machine(flip, switches)
    return total_score

# targets, switches, flips = read_input("10\d10t1.txt")
targets, switches, flips = read_input("10\d10.txt")
print(f"{targets=}")
print(f"{switches=}")
print(f"{flips=}")

min_switch_counters = process_all_machines(targets, switches)
print(f"{min_switch_counters=}")
print(f"{np.sum(min_switch_counters)=}")
total_result = minimize_all_machines(flips, switches)
print(f"{total_result=}")




