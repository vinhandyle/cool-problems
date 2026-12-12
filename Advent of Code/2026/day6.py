# Day 6: Obscured Airfield
# Part 1: 538
# Part 2: 41,52

import lib
import math

def run():
    d = process_input()

    s = int(len(d) ** 0.5)
    grid = [[0 for _ in range(s)] for _ in range(s)]
    fill_grid(d, s, grid)
    print(grid[(s - 1) // 2][(s - 1) // 2])

    fix_grid(grid, (47, 30), (29, 59), (56, 35), 2026)



def fix_grid(grid, p1, p2, p3, v):
    # Get current grid coords
    c1, c2, c3 = p1, p2, p3
    g1, g2, g3, g4 = None, None, None, None
    for i in range(len(grid)):
        for j in range(len(grid)):
            n = grid[i][j]
            if n == '1':
                g1 = (i, j)
            elif n == '2':
                g2 = (i, j)
            elif n == '3':
                g3 = (i, j)
            elif n == str(v):
                g4 = (i, j)

    # Normalize relative to first coord
    f = lambda a, b: (a[0] - b[0], a[1] - b[1])
    g = lambda c, o: (c[0] - o[0], o[1] - c[1])
    d = f(g1, c1)
    n2, n3, n4 = g(f(g2, d), c1), g(f(g3, d), c1), g(f(g4, d), c1)

    # Look through transformations to match second coord
    qf, af = 0, 0
    for i in range(4):
        f1 = rot(inv(n2, 0), i)
        f2 = rot(inv(n2, 1), i)
        f3 = rot(inv(n2, 2), i)
        if f1 == g(c2, c1):
            qf, af = i, 0
        elif f2 == g(c2, c1):
            qf, af = i, 1
        elif f3 == g(c2, c1):
            qf, af = i, 2

    # Brute force third coord (There are 2 relevant orientations, but the orientation seems to be set on program start)
    tp = { inv(n3, 0), inv(n3, 1), inv(n3, 2) }
    assert g(c3, c1) in tp
    t = rot(inv(n4, af), qf)
    print(f'{c1[0] + t[0]},{c1[1] - t[1]}')



def rot(c, q):
    return int(c[0] * math.cos(math.radians(q * 90)) + c[1] * math.sin(math.radians(q * 90))), \
        int(c[0] * math.sin(math.radians(q * 90)) + c[1] * math.cos(math.radians(q * 90)))



def inv(c, axis):
    if axis == 0:
        return c
    elif axis == 1:
        return -c[0], c[1]
    else:
        return c[0], -c[1]



def fill_grid(d, s, grid):
    def get_best_match(target, i, j):
            o = { grid[i - 1][j] if i > 0 else 0, grid[i + 1][j] if i < s - 1 else 0, grid[i][j - 1] if j > 0 else 0, grid[i][j + 1] if j < s - 1 else 0 }
            for n in target:
                if (d[n] | {0}) & o == o:
                    return n
                
    corners, edges, inners = set(), set(), set()
    for n in d:
        if len(d[n]) == 2:
            corners.add(n)
        elif len(d[n]) == 3:
            edges.add(n)
        else:
            inners.add(n)

    grid[0][0] = corners.pop()
    edges |= corners
    for i in range(s):
        for j in range(s) if i == 0 or i == s - 1 else (0, s - 1):
            if grid[i][j] == 0:
                n = get_best_match(edges, i, j)
                grid[i][j] = n
                edges.remove(n)

    for i in range(1, s - 1):
        for j in range(1, s - 1):
            n = get_best_match(inners, i, j)
            grid[i][j] = n
            inners.remove(n)
 


def process_input():
    input, d = lib.read_input('input6.txt'), dict()
    for line in input:
        node, nbrs = line.split('-')
        nbrs = nbrs.split(',')
        if node not in d:
            d[node] = set()
        d[node] |= set(nbrs)
        for nbr in nbrs:
            if nbr not in d:
                d[nbr] = set()
            d[nbr].add(node)
    return d



if __name__ == '__main__':
    run()