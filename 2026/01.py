#!/usr/bin/env python
import os
import sys
import time
from collections import defaultdict

original_stdout = sys.stdout


class WrongAnswer(Exception):
    pass


def get_input(test: bool) -> list[int]:
    data = []
    filename = 'inputs_2026/01_test.txt' if test else 'inputs_2026/01.txt'
    with open(filename, 'r') as file:
        input_ = file.readlines()
        for line in input_:
            data.append(int(line[:-1]))
    return data


def solve(data:list[int])->tuple[int, int]:
    counter = defaultdict(int)
    for number in data:
        counter[number] += 1
    numbers = [(k, v) for k, v in counter.items()]
    numbers.sort(key=lambda x: x[1], reverse=True)
    sum1 = numbers[0][0] * numbers[1][0] * numbers[2][0]
    sum2 = numbers[-1][0] * numbers[-2][0] * numbers[-3][0]
    return sum1, sum2


def main(test: bool):
    data = get_input(test)

    sum1, sum2 = solve(data)

    sys.stdout = original_stdout  # enable print
    print('part1:', sum1)
    if sum1 not in [186276, 43117448]:
        raise WrongAnswer('part1')
    print('part2:', sum2)
    if sum2 not in [193050, 9623400]:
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
