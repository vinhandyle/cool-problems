# Day 1: Dusty Shed
# Part 1: 129518750
# Part 2: 284756420

import lib

def run():
    ids = process_input()

    d = dict()
    for id in ids:
        if id not in d:
            d[id] = 0
        d[id] += 1
    
    sd = sorted(d, key=lambda x : -d[x])
    print(sd[0] * sd[1] * sd[2])
    print(sd[-1] * sd[-2] * sd[-3])



def process_input():
    input = lib.read_input('input1.txt')
    return list(int(s) for s in input)



if __name__ == '__main__':
    run()