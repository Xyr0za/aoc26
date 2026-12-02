from collections import Counter

order = "roygbv"

commands = open("input.txt", "r").readlines()[0].strip()

current = "r"

index_dif = lambda a, b: order.index(b) - order.index(a)
distance  = lambda a, b: (6 + index_dif(a, b)) % 6 if (6 + index_dif(a, b)) % 6 != 0 else 6


total = 0
for command in commands:
    total += distance(current, command)
    current = command

print(total)

counted = Counter(commands)

new_command = ""

for color in "rvbgyo":
    new_command += color * counted[color]

total2 = 0
current = "r"
for command in new_command:
    total2 += distance(current, command)
    current = command

print(total2)
