
def read_input(path):
    rules = []
    sequences = []
    with open(path) as f:
        lines = f.readlines()
    for line in lines:
        if "-" in line:
            rules.append([int(entry) for entry in line.strip("\n").split("-")])
        elif line == "\n":
            continue
        else:
            sequences.append(int(line.strip("\n")))
    return rules, sequences

def check_entry(entry, rules):
    for rule in rules:
        if entry >= rule[0] and entry <= rule[1]:
            return True
    return False

def find_fresh_items(items, rules):
    total_fresh_items = 0
    for item in items:
        if check_entry(item, rules):
            total_fresh_items += 1
    return total_fresh_items



output = 0
orders, tests = read_input("5\d5.txt")
# orders, tests = read_input("5\d5t1.txt")
print(f"{orders=}")
print(f"{tests=}")
output = find_fresh_items(tests, orders)
print(f"{output=}")