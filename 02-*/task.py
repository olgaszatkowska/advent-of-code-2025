
def generate_possible_values(low, high) -> list[int]:
    return list(range(low, high+1))

def count_invalid_in_range(range: list[int]) -> int:
    values = generate_possible_values(*range)

    invalid_values = []

    for val in values:
        as_str = str(val)
        str_len = len(as_str)
        middle = str_len // 2

        if str_len % 2 != 0:
            continue

        p1 = as_str[:middle]
        p2 = as_str[middle:]

        if p1 == p2:
            invalid_values.append(val)

    return sum(invalid_values)

with open("input.txt") as file:
    unprocessed_data = list(file)[0].split(",")

processed_data = [[int(bound) for bound in code.split("-")] for code in unprocessed_data]

total = sum(count_invalid_in_range(r) for r in processed_data)

print(total)
