import copy
import sys


def find_highes_combination(bank: list[str], n:int):
    KEEP = n
    bank_len = len(bank)
    remove = bank_len - KEEP

    stack = []

    for digit in bank:
        while remove > 0 and stack and stack[-1] < digit:
            stack.pop()
            remove -= 1
        stack.append(digit)

    result = stack[:KEEP]

    return int("".join(result))


file_name = sys.argv[1]

with open(file_name) as f:
    lines = list(f)

data = [list(line.strip()) for line in lines]

total_p1 = sum((find_highes_combination(battery, 2) for battery in data))
print("Total for part 1", total_p1)


total_p2 = sum((find_highes_combination(battery, 12) for battery in data))
print("Total for part 2", total_p2)
