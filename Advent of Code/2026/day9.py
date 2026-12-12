# Day 9: Peaceful Parlor
# Part 1: 7875755811
# Part 2: 

import lib

def run():
    board = process_input()

    bd = dict()
    for i in range(len(board)):
        for j in range(len(board[0])):
            bd[(i, j)] = board[i][j]

    # Fill board based on rules
    while True:
        temp = dict()
        for n in bd:
            temp[n] = bd[n]
            if temp[n] == '.':
                v = { '|', '-', 'F', '7', 'L', 'J' }
                # Remove impossible connections
                def check_bdr(d, _n):
                    p = n[0] + d[0], n[1] + d[1]
                    return p not in bd or bd[p] in _n
                if check_bdr((0, -1), { '#', '|', '7', 'J' }):
                    v -= { '-', '7', 'J' }
                if check_bdr((0, 1), { '#', '|', 'F', 'L' }):
                    v -= { '-', 'F', 'L' }
                if check_bdr((-1, 0), { '#', '-', 'L', 'J' }):
                    v -= { '|', 'L', 'J' }
                if check_bdr((1, 0), { '#', '-', 'F', '7' }):
                    v -= { '|', 'F', '7' }
                # Force optimal connections
                def check_nbr(d1, n1, d2, n2):
                    p1 = n[0] + d1[0], n[1] + d1[1]
                    p2 = n[0] + d2[0], n[1] + d2[1]
                    return p1 in bd and bd[p1] in n1 and p2 in bd and bd[p2] in n2
                if check_nbr((-1, 0), { '|', 'F', '7' }, (1, 0), { '|', 'L', 'J' }):    # |
                    v -= { '-', 'F', '7', 'L', 'J' }
                if check_nbr((0, -1), { '-', 'F', 'L' }, (0, 1), { '-', '7', 'J' }):    # -
                    v -= { '|', 'F', '7', 'L', 'J' }
                if check_nbr((-1, 0), { '|', 'F', '7' }, (0, -1), { '-', 'F', 'L' }):   # J
                    v -= { '|', '-', 'F', '7', 'L' }
                if check_nbr((-1, 0), { '|', 'F', '7' }, (0, 1), { '-', '7', 'J' }):    # L
                    v -= { '|', '-', 'F', '7', 'J' }
                if check_nbr((1, 0), { '|', 'L', 'J' }, (0, -1), { '-', 'F', 'L' }):    # 7
                    v -= { '|', '-', 'F', 'L', 'J' }
                if check_nbr((1, 0), { '|', 'L', 'J' }, (0, 1), { '-', '7', 'J' }):     # F
                    v -= { '|', '-', '7', 'L', 'J' }
                # Get best connection
                if len(v) == 1:
                    temp[n] = v.pop()
        if temp == bd:
            break
        for n in temp:
            bd[n] = temp[n]
    
    for i in range(len(board)):
        for j in range(len(board[0])):
            board[i][j] = bd[(i, j)]
    print(get_print_time(board))

    # Fill board to form single circuit
    print(get_print_time(board))



def print_board(board):
    print('\n'.join(''.join(c for c in line) for line in board))



def get_print_time(board):
    d = { '|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13 }
    t = 0
    for i in range(len(board)):
        for j in range(len(board[0])):
            n = board[i][j]
            if n in d:
                t += d[n] * (1 + i + 1000 * j)
    return t
assert get_print_time(['F-7', '|#|', 'L-J']) == 50104



def process_input():
    input = lib.read_input('input9.txt')
    return list(list(c for c in line) for line in input)



if __name__ == '__main__':
    run()