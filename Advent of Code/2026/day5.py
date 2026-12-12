# Day 5: Rhythmic Factory
# Part 1: 21013
# Part 2: 39895704

import lib

def run():
    btns = process_input()

    n = btn_combo(btns, 3)
    print(sum(n))

    n = btn_combo_4(btns)
    print(sum(n))



def btn_combo_4(btns):
    s = {0}
    while True:
        prev, temp = len(s), set()
        for btn in btns:
            temp |= { press(btn, x) for x in s }
            temp = { 0 if x > 9999 else x for x in temp }
        s |= temp
        if len(s) == prev:
            return s



def btn_combo(btns, n):
    s = {0}
    for _ in range(n):
        temp = set()
        for btn in btns:
            temp |= { press(btn, x) for x in s }
        s |= temp
    return s



def press(btn, x):
    if btn == '[bksp]':
        return x // 10
    elif btn == '[oct]':
        return int(str(oct(x))[2:])
    elif '->' in btn:
        return int(str(x).replace(btn[1], btn[4]))
    elif '/' in btn:
        return x // int(btn[2])
    elif '*' in btn:
        return x * int(btn[2])
    else:
        return x * 10 + int(btn[1])



def process_input():
    input = lib.read_input('input5.txt')
    return input[0].strip().split(' ')



if __name__ == '__main__':
    run()
