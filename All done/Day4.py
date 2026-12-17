def min_instructions(s):
    n = len(s)

    for length in range(1, n + 1):
        valid = True
        for r in range(length):
            known = None
            for i in range(r, n, length):
                char = s[i]
                if char == "?":
                    continue
                if known is None:
                    known = char
                elif char != known:
                    valid = False
                    break
            if not valid:
                break
        if valid:
            return length

    return n


def read_lines():
    with open("input.txt", "r") as f:
        return [line.rstrip("\n") for line in f]


def part1():
    return sum(min_instructions(line) for line in read_lines())


def part2():
    combined = "".join(read_lines())
    return min_instructions(combined)


if __name__ == "__main__":
    print("Part 1:", part1())
    print("Part 2:", part2())
