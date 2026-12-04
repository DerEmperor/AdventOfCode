#!/usr/bin/env python
import os
import sys
import time

original_stdout = sys.stdout


class WrongAnswer(Exception):
    pass


def get_input(test: bool) -> list[str]:
    data = []
    filename = 'inputs_2026/04_test.txt' if test else 'inputs_2026/04.txt'
    with open(filename, 'r') as file:
        input_ = file.readlines()
        for line in input_:
            data.append(line[:-1])
    return data


def min_instr(code: str) -> int:
    for length in range(1, len(code) + 1):
        slots: list[str | None] = [None] * length
        for i, c in enumerate(code):
            if c == '?':
                continue
            slot = i % length
            if slots[slot] is not None and slots[slot] != c:
                break
            slots[slot] = c
        else:
            return length
    return len(code)


def part1(codes: list[str]) -> int:
    return sum(min_instr(code) for code in codes)

def part2(codes: list[str]) -> int:
    code = ''.join(codes)
    return min_instr(code)

def main(test: bool):
    data = get_input(test)

    sum1 = part1(data)
    sum2 = part2(data)

    # sys.stdout = original_stdout  # enable print
    print('part1:', sum1)
    if sum1 not in [31, 7931]:
        raise WrongAnswer('part1')
    print('part2:', sum2)
    if sum2 not in [16, 1591]:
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
