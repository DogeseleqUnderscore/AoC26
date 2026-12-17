import math
import sys

def char_at(seed: str, i: int) -> str:
    L = len(seed)
    while i >= L:
        j = i - L
        t = (math.isqrt(8 * j + 1) - 1) // 2   # largest t with t(t+1)/2 <= j
        k = j - t * (t + 1) // 2               # position within block N = t+1
        i = 2 * t - k                          # source index (reversed copy)
    return seed[i]

def solve(seed: str, start: int, length: int, offset: int = 0) -> str:
    s = start - 1 + offset                     # puzzle is 1-indexed
    return "".join(char_at(seed, i) for i in range(s, s + length))

if __name__ == "__main__":
    lines = open(sys.argv[1] if len(sys.argv) > 1 else "input.txt").read().splitlines()
    seed, start, length = (l.split(": ")[1] for l in lines[:3])
    start, length = int(start), int(length)

    print("Part 1:", solve(seed, start, length))
    print("Part 2:", solve(seed, start, length, 100_000_000_000_000))
