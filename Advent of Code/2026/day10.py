# Day 10: Icy Expanse
# Part 1: 36457574400
# Part 2: 

import lib

def run():
    rs = process_input()

    # Solve using BFS
    ans = 1
    for r in rs:
        d, sp = chart_region(r), dict()
        for s in d['@']:
            sp[s], frontier = 0, [s]
            while len(frontier) > 0:
                v = frontier.pop(0)
                for n in { (v[0], v[1] - 1), (v[0], v[1] + 1), (v[0] - 1, v[1]), (v[0] + 1, v[1]) }:
                    if n in d['S']:
                        sp[n] = sp[v] + 1
                        break
                    elif n in d['.'] and n not in sp:
                        sp[n] = sp[v] + 1
                        frontier.append(n)
        ans *= sum(sp[v] for v in d['S'])
    print(ans)



def chart_region(r):
    d = dict()
    for i in range(len(r)):
        for j in range(len(r[0])):
            c = r[i][j]
            if c not in d:
                d[c] = set()
            d[c].add((i, j))
    return d



def process_input():
    input, rs = lib.read_input('input10.txt'), [[]]
    for line in input:
        if len(line.strip()) == 0:
            rs.append([])
        else:
            rs[-1].append(line)
    return rs



if __name__ == '__main__':
    run()