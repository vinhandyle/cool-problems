# Day 4: Perilous Pier
# Part 1: 
# Part 2: 

import lib

def run():
    barcodes = process_input()

    i = 0
    for bc in barcodes:
        i += len(get_instr(bc))
    print(i)



def get_instr(barcode):
    return ''



def process_input():
    input = lib.read_input('input4.txt')
    return input



if __name__ == '__main__':
    run()