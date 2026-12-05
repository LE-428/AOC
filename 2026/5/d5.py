import numpy as np
from dataclasses import dataclass
from itertools import product

@dataclass
class division_operation:
    divisor: int
    def apply(self, input):
        return input // self.divisor
    

@dataclass
class multiplication_operation:
    scalar: int
    def apply(self, input):
        return input * self.scalar


@dataclass
class append_operation:
    suffix: int
    def apply(self, input):
        if input == 0:
            return self.suffix
        else:
            return int(str(input) + str(self.suffix))


@dataclass
class replace_operation:
    old: int
    new: int
    def apply(self, input):
        input_str = list(str(input))
        output_str = [char if char != str(self.old) else str(self.new) for char in input_str]
        return int("".join(output_str))


@dataclass
class change_to_octal_operation:
    def apply(self, input):
        def get_digit(num):
            divisor = 8
            while num // divisor != 0:
                divisor *= 8
            return int(num // (divisor / 8)), int(num % (divisor / 8))

        if input == 0:
            return 0
        octal_representation = []
        remainder = input
        while remainder != 0:
            octal_digit, remainder = get_digit(remainder)
            # print(f"{octal_digit=}")
            # print(f"{remainder=}")
            octal_representation.append(str(octal_digit))
        # print(f"{octal_representation=}")
        # octal_representation = np.flip(octal_representation)
        return int("".join(octal_representation))


@dataclass
class remove_rightmost_digit:
    def apply(self, input):
        if len(str(input)) == 1:
            return 0
        else:
            return input // 10


def read_input(path):
    out_strings = []
    with open(path) as f:
        lines = f.readlines()
    for line in lines:
        out_strings.append(line.strip('\n').split(' '))
        # print(out_strings[-1])
    # out_strings = np.asarray(out_strings)
    # print(np.shape(out_strings))
    return out_strings[0]


def parse_input_to_operation(input):
    input_stripped = input[1:-1]  # Remove the '[]'
    # print(f"{input_stripped=}")
    if '/' in input_stripped:
        operation = division_operation(divisor=int(input_stripped[1:]))
    elif '*' in input_stripped:
        operation = multiplication_operation(scalar=int(input_stripped[1:]))
    elif '->' in input_stripped:
        arrow_index = input_stripped.index('>')
        # print(f"{int(input_stripped[:arrow_index-1])=}")
        # print(f"{int(input_stripped[arrow_index+1:])=}")
        operation = replace_operation(old=int(input_stripped[:arrow_index-1]), new=int(input_stripped[arrow_index+1:]))
    elif 'oct' in input_stripped:
        operation = change_to_octal_operation()
    elif 'bksp' in input_stripped:
        operation = remove_rightmost_digit()
    else:
        operation = append_operation(suffix=int(input_stripped))
    return operation


def parse_input(input):
    operations = []
    for button in input:
        operations.append(parse_input_to_operation(button))
    return operations

def sum_of_reachable_numbers(input):
    operations = parse_input(input)
    num_operations = len(operations)
    max_button_presses = 3
    reachable_numbers = set()
    for num_button_presses in range(1, max_button_presses + 1):
        for button_sequence in product(range(num_operations), repeat=num_button_presses):
            current_value = 0
            for button_index in button_sequence:
                operation = operations[button_index]
                # print(type(operation))
                current_value = operation.apply(input=current_value)
            reachable_numbers.add(current_value)
    result = np.sum(list(reachable_numbers))
    return result
                




inp = read_input("./2026/5/d5.txt")
# inp = read_input("./2026/5/d5t1.txt")
print(f"{inp=}")
result = sum_of_reachable_numbers(inp)
print(f"{result=}")