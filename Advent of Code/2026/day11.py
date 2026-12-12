# Day 11: Sprawling Warehouse
# Part 1: 74046096
# Part 2: 

import lib

def run():
    instr = process_input()

    acc = 2026
    for i in instr:
        acc = eval(i)
    print(acc)

    acc = 2026
    for i in instr[::-1]:
        acc = eval(inverse_instruction(i))
    print(acc)



def inverse_instruction(i):
    return i



def process_input():
    input, instr = lib.read_input('input11.txt'), []
    for line in input:
        if 'if' in line:
            instr.append(f'{line.strip()[6:]} else acc')
        else:
            instr.append(line.strip()[6:])
    return instr



if __name__ == '__main__':
    run()