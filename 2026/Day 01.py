file = open(r"2026/Inputs/Day 01 Input.txt", "r")

nums = file.read().split('\n')

freq = {}


for n in nums:
    freq[n] = freq.get(n, 0) + 1

freq_keys = sorted(freq, key=lambda k:freq[k])

print("Part 1: ", int(freq_keys[-1]) * int(freq_keys[-2]) * int(freq_keys[-3]))

print("Part 2: ", int(freq_keys[0]) * int(freq_keys[1]) * int(freq_keys[2]))

