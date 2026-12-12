# Day 2: Fulminating Farmland 
# Part 1: 3926
# Part 2: 6259

import lib

def run():
    instr = process_input() 
    print(robot(instr))

    d = dict()
    for w in instr:
        if w not in d:
            d[w] = 0
        d[w] += 1

    instr = ''
    for w in 'rvbgyo':
        if w in d:
            instr += w * d[w]
    print(robot(instr))



def robot(instr):
    cd = { 'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5 }
    dist = 0
    for w in instr:
        m = dist % 6
        if m >= cd[w]:
            dist += 6 - (m - cd[w])
        else:
            dist += cd[w] - m
    return dist



def process_input():
    input = lib.read_input('input2.txt')
    return input[0]



if __name__ == '__main__':
    run()