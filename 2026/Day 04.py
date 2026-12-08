file = open(r"2026/Inputs/Day 04 Input.txt", "r")

codes = file.read().split('\n')

def compare(b1, b2): # Compare two blocks of colours, accounting for wildcards
    for i in range(min(len(b1), len(b2))):
        c1, c2 = b1[i], b2[i]
        if (c1 != c2) and (c1 != '?') and (c2 != '?'):
            return False
    return True


def split_block(b, n): # Split a block into parts of length n plus a remainder
    blocks = []
    for _ in range(len(b) // n):
        blocks.append(b[:n])
        b = b[n:]
    blocks.append(b)
    return blocks

def test_blocks(blocks): # Test if a list of blocks are all equivalent to eachother using compare.
    for i, b1 in enumerate(blocks):
        for _, b2 in enumerate(blocks[i+1:]):
            if not compare(b1, b2):
                return False
    return True

def min_inst(code):
    for l in range(1, len(code) + 1): # Test block length l.
        if test_blocks(split_block(code, l)):
            return l

print("Part 1: ", sum([min_inst(c) for c in codes]))

print("Part 2: ", min_inst(''.join(codes)))
    

