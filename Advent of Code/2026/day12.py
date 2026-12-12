# Day 12: Unfathomable Workshop
# Part 1: 

import lib

def run():
    r, m = process_input()

    er = r['T']
    for _ in range(1):
        er = expand(r, er)
    em = expand(m, er)
    print(get_shortest_path(em))



def get_shortest_path(room):
    return len(room[0])



def expand(d, base):
    exp = list(list('' for _ in range(len(base) ** 2)) for _ in range((len(base) ** 2)))
    for i in range(len(base)):
        for j in range(len(base[0])):
            room = d[base[i][j]]
            for k in range(len(room)):
                for l in range(len(room[0])):
                    exp[i * len(room) + k][j * len(room[0]) + l] = room[k][l]
    return exp



def print_room(room):
    print('\n'.join(''.join(line) for line in room))



def process_input():
    input = lib.read_input('input12.txt')
    r_rooms, m_rooms, n = dict(), dict(), None
    temp, temp2 = [], []
    for line in input:
        if 'Room' in line:
            if len(temp) > 0:
                r_rooms[n], m_rooms[n] = temp
                temp = []
            n = line[6]
        elif line.strip() == '':
            if len(temp2) > 0:
                temp.append(temp2)
            temp2 = []
        else:
            temp2.append(line.strip())
    r_rooms[n], m_rooms[n] = temp[0], temp2
    return r_rooms, m_rooms



if __name__ == '__main__':
    run()