#!/usr/bin/env python
import os
import sys
import time
from math import ceil, floor

original_stdout = sys.stdout


class WrongAnswer(Exception):
    pass


def get_input(test: bool) -> list[str]:
    data = []
    filename = 'inputs_2020/05_test.txt' if test else 'inputs_2020/05.txt'
    with open(filename, 'r') as file:
        input_ = file.readlines()
        for line in input_:
            data.append(line[:-1])
    return data


def get_seat_id(seat: str) -> int:
    row_min = 0
    row_max = 127
    for c in seat[:7]:
        mid = (row_max + row_min) / 2
        if c == 'F':
            row_max = floor(mid)
        else:
            row_min = ceil(mid)
    row = row_min

    col_min = 0
    col_max = 7
    for c in seat[7:]:
        mid = (col_max + col_min) / 2
        if c == 'L':
            col_max = floor(mid)
        else:
            col_min = ceil(mid)
    col = col_min
    return row * 8 + col


def part1(seats: list[int]) -> int:
    return max(seats)


def part2(seats: list[int]) -> int:
    all_seats = set(range(85, 890))
    candidates = all_seats -set(seats)
    return candidates.pop()


def main(test: bool):
    data = get_input(test)
    seat_ids = [get_seat_id(seat) for seat in data]

    sum1 = part1(seat_ids)
    if test:
        sum2 = 0
    else:
        sum2 = part2(seat_ids)

    sys.stdout = original_stdout  # enable print
    print('part1:', sum1)
    if sum1 not in [820, 890]:
        raise WrongAnswer('part1')
    print('part2:', sum2)
    if sum2 not in [0, 651]:
        raise WrongAnswer('part2')


if __name__ == '__main__':
    startTime = time.time()

    try:
        print('Test')
        main(True)
        print('real')
        #sys.stdout = open(os.devnull, 'w')  # suppress test prints
        main(False)

    finally:
        executionTime = (time.time() - startTime)

        if executionTime < 60:
            print(f'Execution time: {round(executionTime * 1000, 3)}  ms')
        else:
            print(f'Execution time: {round(executionTime, 3)} s')
