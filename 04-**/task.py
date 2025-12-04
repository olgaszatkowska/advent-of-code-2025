import sys
import time

file_name = sys.argv[1]

with open(file_name) as f:
    lines = [list(line.strip()) for line in list(f)]

def find_pickable_paper_rolls(lines: list[list[str]]) -> list[tuple[int, int]]:
    pickable = []

    directions = [(-1, -1), (-1, 0), (-1, 1), (0, 1), (0, -1), (1, -1), (1, 0), (1, 1)]
    max_paper_rolls = 4
    paper_roll = "@"

    max_i = len(lines)

    for i in range(max_i):
        for j in range(len(lines[i])):
            element = lines[i][j]

            if element != paper_roll:
                continue

            total_adjacent = 0

            for d_i, d_j in directions:
                check_i = i + d_i
                check_j = j + d_j

                is_check_i_valid = (check_i >= 0) and (check_i < max_i)

                if not is_check_i_valid:
                    continue

                check_max_j = len(lines[check_i])
                is_check_j_valid = (check_j >= 0) and (check_j < check_max_j)

                if is_check_i_valid and is_check_j_valid:
                    total_adjacent += bool(lines[check_i][check_j] == paper_roll)

            if total_adjacent < max_paper_rolls:
                pickable.append((i,j))

    return pickable

def pick_paper_rolls(lines: list[list[str]], paper_rolls: list[tuple[int, int]]):
    for i, j in paper_rolls:
        lines[i][j] = "."

total = 0

while True:
    paper_rolls_to_pick = find_pickable_paper_rolls(lines)

    count = len(paper_rolls_to_pick)

    if count == 0:
        break

    total += count

    pick_paper_rolls(lines, paper_rolls_to_pick)

    for line in lines:
        print("  ".join(line))

    print("\n")

print(total)