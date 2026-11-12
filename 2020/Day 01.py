file = open(r"2020/Inputs/Day 01 Input.txt", "r")
nums = [int(n) for n in file.read().split('\n')]


def two_search(target):
    seen = set()

    for n in nums:
        if target - n in seen:
            return (target - n) * n
        else:
            seen.add(n)

    return 0

print("Part 1: ", two_search(2020))

for n in nums:
    result = two_search(2020 - n)

    if result:
        print("Part 2: ", n * result)
        break
