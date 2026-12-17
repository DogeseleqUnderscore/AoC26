input = open("input.txt", "r", encoding="utf-8").readlines()

each_count = {}

for number in input:
    if number not in each_count:
        each_count[number] = 1
    else:
        each_count[number] += 1

sorted_desc = dict(sorted(each_count.items(), key=lambda x: x[1], reverse=True)[:3])
sorted_asc = dict(sorted(each_count.items(), key=lambda x: x[1])[:3])

result = None

for element in sorted_desc:
    if result:
        result = result * int(element)
    else:
        result = int(element)

print(f"Part 1: {result}")

result = None

for element in sorted_asc:
    if result:
        result = result * int(element)
    else:
        result = int(element)

print(f"Part 2: {result}")
