#!/usr/bin/env python
import os
import sys
import time
from collections import defaultdict
from itertools import cycle

original_stdout = sys.stdout


class WrongAnswer(Exception):
    pass


def get_input(test: bool) -> str:
    data = []
    filename = 'inputs_2026/02_test.txt' if test else 'inputs_2026/02.txt'
    with open(filename, 'r') as file:
        input_ = file.readlines()
        data = input_[0][:-1]
    return data


def part1(program: str) -> int:
    path = cycle('roygbv')
    res = 0
    cnt = 0
    for c in program:
        while (tmp := next(path)) != c:
            cnt += 1
        res += cnt
        cnt = 1
    return res


def part2(program: str) -> int:
    cnt = defaultdict(int)
    for c in program:
        cnt[c] += 1
    res = 1
    for c in 'rvbgyo':
        res += cnt[c] * 6 - 1
    return res


def main(test: bool):
    data = get_input(test)

    sum1 = part1(data)
    sum2 = part2(data)

    sys.stdout = original_stdout  # enable print
    print('part1:', sum1)
    if sum1 not in [17, 3625]:
        raise WrongAnswer('part1')
    print('part2:', sum2)
    if sum2 not in [103, 6007]:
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
