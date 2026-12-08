#!/usr/bin/env python
import os
import sys
import time
from math import isqrt

original_stdout = sys.stdout


class WrongAnswer(Exception):
    pass


def get_input(test: bool) -> tuple[str, int, int]:
    filename = 'inputs_2026/08_test.txt' if test else 'inputs_2026/08.txt'
    with open(filename, 'r') as file:
        input_ = file.readlines()
        seed = input_[0][6:-1]
        start = int(input_[1][16:-1])
        length = int(input_[2][17:-1])
    return seed, start, length


def part1(seed: str, start: int, length: int) -> str:
    step = 1
    seed += seed[0]
    while len(seed) < start + length:
        seed += seed[2 * step:step - 1:-1]
        step += 1
    return seed[start - 1:start + length - 1]


def seed_index(position: int, seed_length: int) -> int:
    """map a 1-based position in the extended string to a 1-based index in the seed"""
    while position > seed_length:
        # position inside the appended part
        offset = position - seed_length
        # step n with T(n-1) < offset <= T(n)
        step = (isqrt(8 * offset + 1) - 1) // 2
        if step * (step + 1) // 2 < offset:
            step += 1
        # index inside block `step` (1..step)
        inner = offset - (step - 1) * step // 2
        # block is the reverse of positions step..2*step-1
        position = 2 * step - inner
    return position


def part2(seed: str, start: int, length: int) -> str:
    return ''.join(
        seed[seed_index(start + i, len(seed)) - 1]
        for i in range(length)
    )


def main(test: bool):
    seed, start, length = get_input(test)

    sum1 = part1(seed, start, length)
    sum2 = part2(seed, start + 100_000_000_000_000, length)

    # sys.stdout = original_stdout  # enable print
    print('part1:', sum1)
    if sum1 not in ['dceacbed', 'qrchgnvjnqjhgnqr']:
        raise WrongAnswer('part1')
    print('part2:', sum2)
    if sum2 not in ['edebcaac', 'hgqnvjrchhjqrchg']:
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
