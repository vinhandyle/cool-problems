# Day 7: Lava Flows
# Part 1: 19154,14022
# Part 2: 

import lib

def run():
    locs = process_input()

    # Process instructions as-is
    temp, d = dict(), dict()
    for k in locs:
        if type(locs[k]) is str:
            d[k] = eval(locs[k])
        else:
            reqs, expr = locs[k]
            if all(r in d for r in reqs):
                d[k] = eval(expr)
            else:
                for r in reqs:
                    if r not in d:
                        instr = None
                        if ']+' in expr or ']-' in expr:
                            c = expr.split(',')
                            c = c[0].replace(r, k), c[1].replace(r, k)
                            instr = k, f'{c[0].replace('-', '+') if '+' in c[0] else c[0].replace('+', '-')}{c[1].replace('-', '+') if '+' in c[1] else c[1].replace('+', '-')}'
                        else:
                            r2 = (set(reqs) - {r}).pop()
                            instr = (k, r2), f'(2 * d["{k}"][0] - d["{r2}"][0], 2 * d["{k}"][1] - d["{r2}"][1])'
                        if r not in temp:
                            temp[r] = set()
                        temp[r].add(instr)

    # Add inferred instructions
    for k in temp:
        if k not in locs:
            locs[k] = temp[k]

    # Recursively solve from end
    def proc_instr(k, instr, mem):
        reqs, expr = instr
        if not all(r in d for r in reqs):
            for r in reqs:
                if r in mem:
                    #print(k, r, reqs, mem)
                    return
                if r not in d:
                    recursive(r, mem | {r})
        if all(r in d for r in reqs):
            d[k] = eval(expr)            
    def recursive(k, mem):
        if k in locs:
            if type(locs[k]) is set:
                for i in locs[k]:
                    proc_instr(k, i, mem)
            else:
                proc_instr(k, locs[k], mem)

    end = 'SHOVEL'
    recursive(end, set())
    print(f'{d[end][0]},{d[end][1]}')

    end = 'X'
    recursive(end, set())
    print(f'{d[end][0]},{d[end][1]}')



def process_input():
    input, locs = lib.read_input('input7.txt'), dict()
    for line in input:
        w = line.strip().split(' ')
        if 'at' in line:
            locs[w[0]] = f'({w[-1]})'
        elif 'from' in line:
            c = w[2].split(',')
            locs[w[0]] = (w[-1],), f'(d["{w[-1]}"][0]{c[0]}, d["{w[-1]}"][1]{c[1]})'
        elif 'between' in line:
            locs[w[0]] = (w[3], w[5]), f'((d["{w[3]}"][0] + d["{w[5]}"][0]) // 2, (d["{w[3]}"][1] + d["{w[5]}"][1]) // 2)'
    return locs



if __name__ == '__main__':
    run()