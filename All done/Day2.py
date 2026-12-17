import sys
from collections import Counter
from itertools import pairwise

ORDER = "roygbv"
N = len(ORDER)

input = open("input.txt", "r", encoding = "utf-8").read().strip()

def dist(a, b):
    return (ORDER.index(b) - ORDER.index(a) - 1) % N + 1

def total(path):
    return sum(dist(a, b) for a, b in pairwise(path))

def part1(program):
    return total("r" + program)

def part2(program):
    left = Counter(program)
    path = ["r"]
    while left:
        cur = path[-1]
        nxt = max(left, key=lambda w: dist(cur, w))
        path.append(nxt)
        left[nxt] -= 1
        if not left[nxt]:
            del left[nxt]
    return total(path)

print("Part 1:", part1(input))
print("Part 2:", part2(input))
