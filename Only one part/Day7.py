input_lines = open("input.txt", "r").read().splitlines()

shovel_between = []

def find_line(item_id):
    for line in input_lines:
        spliced = line.split(" ")
        if spliced[0] == item_id:
            return spliced
    return None

for line in input_lines:
    if line.startswith("SHOVEL is between "):
        pos_part = line[len("SHOVEL is between "):]
        shovel_between = pos_part.split(" and ")
        break

print(shovel_between)

def find_target(target):
    if target.startswith(" "):
        target = target[1:]

    line = find_line(target)
    if line is None:
        raise ValueError(f"Not found: {target}")
    joined = " ".join(line)
    if " is between " in joined:
        # "NAME is between A and B"
        parts = joined.split(" is between ", 1)[1]
        a, b = parts.split(" and ", 1)
        fx1, fy1 = find_target(a.strip())
        fx2, fy2 = find_target(b.strip())
        return (fx1 + fx2) // 2, (fy1 + fy2) // 2
    if " is at " in joined:
        coord = joined.split(" is at ", 1)[1].strip()
        sp = coord.split(",")
        return int(sp[0]), int(sp[1])
    if " from " in joined:
        left, ref = joined.split(" from ", 1)
        ref = ref.strip()
        off_str = left.split(" is ", 1)[1].strip()
        fx, fy = find_target(ref)
        off = off_str.split(",")
        x = int(off[0]) + fx
        y = int(off[1]) + fy
        return x, y
    raise ValueError(f"Unknown format for {target}: {line}")


fx1, fy1 = find_target(shovel_between[0])
fx2, fy2 = find_target(shovel_between[1])
x = (fx1 + fx2) // 2
y = (fy1 + fy2) // 2
print(f"Answer: {x},{y}")
