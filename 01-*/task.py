data = []

with open("input.txt") as file:
    for line in file:
        direction = line[0]
        count = int(line[1:])
        data.append((direction, count))

current_point = 50
reaches_zero = 0
passthrough_zero = 0

for direction, steps in data:
    if direction == "R":
        passthrough_zero += steps // 100
        steps %= 100
        start = current_point
        end = (current_point + steps) % 100
        if end < start:
            passthrough_zero += 1
        current_point = end

    elif direction == "L":
        passthrough_zero += steps // 100
        steps %= 100
        start = current_point
        end = (current_point - steps) % 100
        if end > start:
            passthrough_zero += 1
        current_point = end

    if current_point == 0:
        reaches_zero += 1

print("Reaches zero:", reaches_zero)
print("Passes through zero:", passthrough_zero)
