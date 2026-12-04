#!/usr/bin/env python
import os
import sys
import time

original_stdout = sys.stdout


class WrongAnswer(Exception):
    pass


def get_input(test: bool) -> list[int]:
    data = []
    filename = 'inputs_2020/09_test.txt' if test else 'inputs_2020/09.txt'
    with open(filename, 'r') as file:
        input_ = file.readlines()
        for line in input_:
            data.append(int(line[:-1]))
    return data


def part1(data: list[int], l: int) -> int:
    for i in range(l, len(data)):
        a = data[i]
        valid = False
        for j in range(i - l, i):
            for k in range(j + 1, i):
                if data[j] + data[k] == a:
                    valid = True
                    break
            if valid:
                break
        if not valid:
            return a
    assert False


def part2(data: list[int], goal: int) -> int:
    nums = None
    for i in range(len(data)):
        for j in range(i + 2, len(data)+1):
            if sum(data[i:j]) == goal:
                nums = data[i:j]
                break
        if nums is not None:
            break
    assert nums is not None
    nums.sort()
    return nums[0]+nums[-1]

def main(test: bool):
    data = get_input(test)

    sum1 = part1(data, 5 if test else 25)
    sum2 = part2(data, sum1)

    # sys.stdout = original_stdout  # enable print
    print('part1:', sum1)
    if sum1 not in [127, 105950735]:
        raise WrongAnswer('part1')
    print('part2:', sum2)
    if sum2 not in [62, 13826915]:
        raise WrongAnswer('part2')


if __name__ == '__main__':
    startTime = time.time()

    try:
        print('Test')
        main(True)
        print('real')
        # sys.stdout = open(os.devnull, 'w')  # suppress test prints
        main(False)

    finally:
        executionTime = (time.time() - startTime)

        if executionTime < 60:
            print(f'Execution time: {round(executionTime * 1000, 3)}  ms')
        else:
            print(f'Execution time: {round(executionTime, 3)} s')
