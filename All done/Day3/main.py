input = open("input.txt", "r", encoding="utf-8").read()

def solve(data):
    grid = data.strip().splitlines()

    rows = len(grid)
    cols = len(grid[0])

    result = 0

    for y in range(rows):
        for x in range(cols):
            if grid[y][x] != '#':
                continue

            for size in range(1, min(rows - y, cols - x)):
                if (
                    grid[y][x + size] == '#' and
                    grid[y + size][x] == '#' and
                    grid[y + size][x + size] == '#'
                ):
                    result += 1

    return result

print(solve(input))
