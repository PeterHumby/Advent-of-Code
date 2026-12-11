file = open(r"2026/Inputs/Day 11 Input.txt", "r")

cmds = file.read().split('\n')

acc = 2026

def invert(cmd): # Invert a command
    return 'acc = ' + ''.join([{"-": "+", "+": "-"}[c] if c in ["-", "+"] else c for c in ["+"] + cmd.split('=')[1].split(" ")])
    
def execute(acc, cmd, condition='True'):
    if eval(condition):
        acc = eval(cmd.split("=")[1])
    return acc

# for c in cmds:
#     acc = execute(acc, *c.split(" if "))
#     print(acc)

cmd = "acc = 4000 - acc"
acc = 2026

print(execute(acc, *cmd.split(" if ")))