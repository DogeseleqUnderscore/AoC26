import re
import sys
from collections import deque

SCREEN_LIMIT = 9999

def press(v, b):
    s = str(v)
    if b == 'oct':
        return int(oct(v)[2:])
    if b == 'bksp':
        return int(s[:-1] or 0)
    if b.startswith('*'):
        return v * int(b[1:])
    if b.startswith('/'):
        return v // int(b[1:])
    if '->' in b:
        a, c = b.split('->')
        return int(s.replace(a, c))
    return int(b) if v == 0 else int(s + b)


def part1(buttons, presses=3):
    seen, frontier = {0}, {0}
    for _ in range(presses):
        frontier = {press(v, b) for v in frontier for b in buttons} - seen
        seen |= frontier
    return sum(seen)


def part2(buttons, limit=SCREEN_LIMIT):
    seen, q = {0}, deque([0])
    while q:
        v = q.popleft()
        for b in buttons:
            n = press(v, b)
            if n <= limit and n not in seen:
                seen.add(n)
                q.append(n)
    return sum(seen)



text = open("input.txt", "r", encoding="utf-8").read()
buttons = re.findall(r'\[([^\]]+)\]', text)
print(f"Part 1: {part1(buttons)}")
print(f"Part 2: {part2(buttons)}")
