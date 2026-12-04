file = open(r"2026/Inputs/Day 04 Input.txt", "r")

codes = file.read().split('\n')

print(codes)



def compare(b1, b2): # Compare two blocks of colours, accounting for wildcards
    if len(b1) != len(b2):
        return False
    for i, c1 in enumerate(b1):
        c2 = b2[i]
        if (c1 != c2) and (c1 != '?') and (c2 != '?'):
            return False
    return True


