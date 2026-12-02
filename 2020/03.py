#!/usr/bin/env python
import os
import sys
import time

original_stdout = sys.stdout


class WrongAnswer(Exception):
    pass


def get_input(test: bool) -> list[str]:
    data = []
    filename = 'inputs_2020/03_test.txt' if test else 'inputs_2020/03.txt'
    with open(filename, 'r') as file:
        input_ = file.readlines()
        for line in input_:
            data.append(line[:-1])
    return data


def cnt_trees(data: list[str], dx: int, dy: int) -> int:
    x = 0
    y = 0
    l = len(data[0])
    res = 0
    while y < len(data):
        if data[y][x % l] == '#':
            res += 1
        x += dx
        y += dy
    return res


def part1(data: list[str]) -> int:
    return cnt_trees(data, 3, 1)


def part2(data: list[str]) -> int:
    res = 1
    for dx, dy in ((1, 1), (3, 1), (5, 1), (7, 1), (1, 2)):
        res *= cnt_trees(data, dx, dy)
    return res


def main(test: bool):
    data = get_input(test)

    sum1 = part1(data)
    sum2 = part2(data)

    sys.stdout = original_stdout  # enable print
    print('part1:', sum1)
    if sum1 not in [7, 232]:
        raise WrongAnswer('part1')
    print('part2:', sum2)
    if sum2 not in [336, 3952291680]:
        raise WrongAnswer('part2')


if __name__ == '__main__':
    startTime = time.time()

    try:
        print('Test')
        main(True)
        print('real')
        sys.stdout = open(os.devnull, 'w')  # suppress test prints
        main(False)

    finally:
        executionTime = (time.time() - startTime)

        if executionTime < 60:
            print(f'Execution time: {round(executionTime * 1000, 3)}  ms')
        else:
            print(f'Execution time: {round(executionTime, 3)} s')
