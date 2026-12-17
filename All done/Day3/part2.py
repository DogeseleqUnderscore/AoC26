input = open("input.txt", "r").read()

def solve(data):
    grid = data.strip().splitlines()

    trees = {
        (x, y)
        for y, row in enumerate(grid)
        for x, char in enumerate(row)
        if char == '#'
    }

    result = 0

    for x1, y1 in trees:
        for x2, y2 in trees:
            dx = x2 - x1
            dy = y2 - y1

            # Unikamy liczenia tego samego kwadratu
            if dx <= 0 or dy < 0:
                continue

            p3 = (x1 - dy, y1 + dx)
            p4 = (x2 - dy, y2 + dx)

            if p3 in trees and p4 in trees:
                result += 1

    return result

print(solve(input))
