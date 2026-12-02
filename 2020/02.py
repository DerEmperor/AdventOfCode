#!/usr/bin/env python
import os
import re
import sys
import time

original_stdout = sys.stdout


class WrongAnswer(Exception):
    pass


def get_input(test: bool) -> list[tuple[int, int, str, str]]:
    data = []
    re_line = re.compile(r'(\d+)-(\d+) ([a-z]): ([a-z]+)\n')
    filename = 'inputs_2020/02_test.txt' if test else 'inputs_2020/02.txt'
    with open(filename, 'r') as file:
        input_ = file.readlines()
        for line in input_:
            match = re_line.fullmatch(line)
            assert match is not None
            a, b, c, d = match.groups()
            data.append((int(a), int(b), c, d))
    return data


def part1(data: list[tuple[int, int, str, str]]) -> int:
    res = 0
    for a, b, c, d in data:
        cnt = d.count(c)
        if a <= cnt <= b:
            res += 1
    return res


def part2(data: list[tuple[int, int, str, str]]) -> int:
    res = 0
    for a, b, c, d in data:
        if (d[a - 1] == c) ^ (d[b - 1] == c):
            res += 1
    return res


def main(test: bool):
    data = get_input(test)

    sum1 = part1(data)
    sum2 = part2(data)

    sys.stdout = original_stdout  # enable print
    print('part1:', sum1)
    if sum1 not in [2, 416]:
        raise WrongAnswer('part1')
    print('part2:', sum2)
    if sum2 not in [1, 688]:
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
