# Day 3: Foggy Forest
# Part 1: 352
# Part 2: 1794

import lib

def run():
    f = process_input()

    # Regular squares
    trees = 0
    for row in range(len(f)):
        for col in range(len(f[row])):
            if f[row][col] == '#':
                for i in range(row + 1, len(f)):
                    j = col + i - row
                    try:
                        if f[i][col] == '#' and f[row][j] == '#' and f[i][j] == '#':
                            trees += 1
                    except:
                        pass
    print(trees)

    # Rhombuses (quadrant 1 rotation)
    for row in range(len(f)):
            for col in range(len(f[row])):
                if f[row][col] == '#':
                    for i in range(0, row):
                        for j in range(col + 1, len(f[row])):
                            dr, dc = i - row, j - col
                            try:
                                if f[i][j] == '#' and f[row + dc][col - dr] == '#' and f[i + dc][j - dr] == '#':
                                    trees += 1
                            except:
                                pass
    print(trees)



def process_input():
    input = lib.read_input('input3.txt')
    return input



if __name__ == '__main__':
    run()