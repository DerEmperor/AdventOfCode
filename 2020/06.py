#!/usr/bin/env python
import os
import sys
import time

original_stdout = sys.stdout


class WrongAnswer(Exception):
    pass


def get_input(test: bool) -> list[list[str]]:
    data = [[]]
    filename = 'inputs_2020/06_test.txt' if test else 'inputs_2020/06.txt'
    with open(filename, 'r') as file:
        input_ = file.readlines()
        for line in input_:
            if line == '\n':
                data.append([])
                continue
            data[-1].append(line[:-1])
    return data


def part1(data: list[list[str]]) -> int:
    res = 0
    for group in data:
        answers = set(group[0])
        for person in group[1:]:
            answers |= set(person)
        res += len(answers)
    return res


def part2(data: list[list[str]]) -> int:
    res = 0
    for group in data:
        answers = set(group[0])
        for person in group[1:]:
            answers &= set(person)
        res += len(answers)
    return res


def main(test: bool):
    data = get_input(test)

    sum1 = part1(data)
    sum2 = part2(data)

    # sys.stdout = original_stdout  # enable print
    print('part1:', sum1)
    if sum1 not in [11, 6335]:
        raise WrongAnswer('part1')
    print('part2:', sum2)
    if sum2 not in [6, 3392]:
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
