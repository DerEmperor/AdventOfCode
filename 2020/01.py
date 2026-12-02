#!/usr/bin/env python
import os
import sys
import time

original_stdout = sys.stdout


class WrongAnswer(Exception):
    pass


def get_input(test: bool) -> list[int]:
    data = []
    filename = 'inputs_2020/01_test.txt' if test else 'inputs_2020/01.txt'
    with open(filename, 'r') as file:
        input_ = file.readlines()
        for line in input_:
            data.append(int(line[:-1]))
    return data


def part1(nums: list[int]) -> int:
    for i, a in enumerate(nums):
        for b in nums[i + 1:]:
            if a + b == 2020:
                return a * b
    assert False


def part2(nums: list[int]) -> int:
    for i, a in enumerate(nums):
        for j, b in enumerate(nums[i + 1:], i + 1):
            for c in nums[i + 1:]:
                if a + b + c == 2020:
                    return a * b * c
    assert False


def main(test: bool):
    data = get_input(test)

    sum1 = part1(data)
    sum2 = part2(data)

    sys.stdout = original_stdout  # enable print
    print('part1:', sum1)
    if sum1 not in [514579, 138379]:
        raise WrongAnswer('part1')
    print('part2:', sum2)
    if sum2 not in [241861950, 85491920]:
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
