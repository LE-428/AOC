import numpy as np

def read_input(path):
    out_strings = []
    with open(path) as f:
        lines = f.readlines()
    for line in lines:
        out_strings.append(list(line.strip('\n')))
        # print(out_strings[-1])
    # out_strings = np.asarray(out_strings)
    # print(np.shape(out_strings))
    return out_strings

def read_input_omit_newlines(path):
    out_string = []
    with open(path) as f:
        lines = f.readlines()
    for line in lines:
        out_string.extend(list(line.strip('\n')))
        # print(out_strings[-1])
    # out_strings = np.asarray(out_strings)
    # print(np.shape(out_strings))
    return [out_string]

def find_minimal_print_instruction(barcode):

    def compare_snippets(barcode, snippet_length, barcode_length):
        current_snippet = barcode[:snippet_length]
        print(f"{current_snippet=}")
        # print(barcode_length, snippet_length)
        # We can skip the first comparison (current_snippet with current_snippet)
        for barcode_snippet_index in range(1, barcode_length // snippet_length + 1):
            print(f"{barcode_snippet_index=}")
            # We only need to compare up to the last entry of the barcode
            right_index = np.min([(barcode_snippet_index + 1) * snippet_length, barcode_length])
            comparison_snippet = barcode[(barcode_snippet_index + 0) * snippet_length : right_index]
            print(f"{comparison_snippet=}")
            # If the lists have different lenghts, zip will stop at the length of the shorter one
            for snippet_index, (curr_char, comp_char) in enumerate(zip(list(current_snippet), list(comparison_snippet))):
                # print(curr_char, comp_char)
                if comp_char == '?':  # We compare with a "joker"
                    continue
                if curr_char == '?':  # We need to substitute the '?', if comp_char == '?', nothing happens
                    print(f"{comp_char=}")
                    print(f"{curr_char=}")
                    print(f"{current_snippet=}")
                    print(f"{snippet_index=}")
                    if snippet_length == 1:
                        current_snippet = comp_char
                    else:
                        current_snippet[snippet_index] = comp_char
                    continue
                if comp_char != curr_char:
                    print("failed")
                    return False
        return True


    barcode_length = len(barcode)
    print(f"{barcode=}")
    for snippet_length in range(1, barcode_length + 1):
        if compare_snippets(barcode, snippet_length, barcode_length):
            return snippet_length

            
def count_print_instructions(input):
    total_instructions = []
    for barcode in input:
        min_instructions = find_minimal_print_instruction(barcode)
        total_instructions.append(min_instructions)
    print(f"{total_instructions=}")
    return np.sum(total_instructions)



# inp = read_input("./2026/4/d4.txt")
# inp = read_input("./2026/4/d4t1.txt")
inp = read_input_omit_newlines("./2026/4/d4.txt")
# inp = read_input_omit_newlines("./2026/4/d4t2.txt")
# inp = [list("?rv")]
print(f"{inp=}")
result = count_print_instructions(inp)
print(f"{result=}")

