import re

lines = open("input.txt").read().splitlines()
grid = [list(line) for line in lines]

trees = [[m for m in re.finditer(r"#", line)] for line in lines]

total = 0

for index, row in enumerate(trees):
    for tree in row:

        max_square = min(
            len(lines[0]) - tree.start() - 1,
            len(lines) - index - 1
        )

        for size in range(1, max_square+1):
            corners = [
                (index, tree.start()),
                (index, tree.start() + size),
                (index + size, tree.start()),
                (index + size, tree.start() + size)
            ]
            if all(
                grid[i][j] == "#" for i, j in corners
            ):
                total += 1

print(
    total
)

rows = len(grid)
cols = len(grid[0])
total2 = 0

for r, row in enumerate(trees):
    for C in row:
        c = C.start()
        for dr in range(0, min(c + 1, rows - r)):
            for dc in range(1, min(cols - c, rows - r - dr)):
                corners = [
                    (r, c),
                    (r + dr, c + dc),
                    (r + dr + dc, c + dc - dr),
                    (r + dc, c - dr)
                ]
                if all(grid[i][j] == "#" for i, j in corners):
                    total2 += 1

print(total2)
