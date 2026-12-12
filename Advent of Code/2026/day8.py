# Day 8: Word Pass
# Part 1: jgbgqwfjgqnkfwbg
# Part 2: 

import lib

def run():
    seed, p_start, p_len = process_input()

    pwd = brute_force(seed, p_start, p_len)
    print(pwd)

    pwd = smaller_bf(seed, p_start, p_len)
    print(pwd)

    pwd = faster(seed, p_start + 100000000000000, p_len)
    print(pwd)



def faster(seed, p_start, p_len):
    return



def smaller_bf(seed, p_start, p_len):
    # Get max window sized needed
    a, b, c = len(seed), len(seed), 1
    while b < p_start + p_len:
        a += c - 1
        b += c
        c += 1

    # Slide window
    window, n = list(c for c in seed), 1
    while len(window) < a:
        for i in range(n):
            window.append(window[n - i - 1])
        window = window[1:]
        n += 1
    return ''.join(window[p_start - c : p_start + p_len - c])



def brute_force(seed, p_start, p_len):
    # Put seed on tape
    tape = list('' for _ in range(2 * p_start + p_len))
    for i in range(len(seed)):
        tape[i] = seed[i]

    # Extend seed
    i, j = 0, len(seed)
    while tape[p_start + p_len] == '':
        for k in range(i + 1):
            tape[j + k] = tape[2 * i - k]
        i += 1
        j += i
    return ''.join(tape[p_start - 1 : p_start + p_len - 1])



def process_input():
    input = lib.read_input('input8.txt')
    return input[0][len('Seed: '):], \
        int(input[1][len('Password start: '):]), \
            int(input[2][len('Password length: '):])



if __name__ == '__main__':
    run()