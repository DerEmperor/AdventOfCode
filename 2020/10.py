#!/usr/bin/env python
import os
import sys
import time

original_stdout = sys.stdout


class WrongAnswer(Exception):
    pass


def get_input(test: bool) -> list[int]:
    data = []
    filename = 'inputs_2020/10_test.txt' if test else 'inputs_2020/10.txt'
    with open(filename, 'r') as file:
        input_ = file.readlines()
        for line in input_:
            data.append(int(line[:-1]))
    return data


def part1(data: list[int]) -> int:
    dif1 = 0
    dif3 = 1
    data = sorted(data)
    data.insert(0, 0)
    for i in range(1, len(data)):
        a = data[i - 1]
        b = data[i]
        match (b - a):
            case 1:
                dif1 += 1
            case 2:
                pass
            case 3:
                dif3 += 1
            case _:
                assert False, f'{a}, {b}'
    return dif1 * dif3


def calc_possibilities(batch: list[int], idx: int = 1) -> int:
    if len(batch) < 3:
        return 1
    if idx >= len(batch) - 1:
        return 1
    res = 0
    res += calc_possibilities(batch, idx + 1)
    # we can delete the adapter, if the resulting gab is at most 3
    if batch[idx + 1] - batch[idx - 1] <= 3:
        val = batch.pop(idx)
        res += calc_possibilities(batch, idx)
        batch.insert(idx, val)
    return res


def part2(data: list[int]) -> int:
    data = sorted(data)
    data.insert(0, 0)
    data.append(data[-1] + 3)
    res = 1
    batch = [data[0]]
    for i in range(1, len(data)):
        a = data[i - 1]
        b = data[i]
        if b - a == 3:
            res *= calc_possibilities(batch)
            batch = []
        batch.append(b)

        pass
    return res


def main(test: bool):
    data = get_input(test)

    sum1 = part1(data)
    sum2 = part2(data)

    # sys.stdout = original_stdout  # enable print
    print('part1:', sum1)
    if sum1 not in [7 * 5, 22 * 10, 2760]:
        raise WrongAnswer('part1')
    print('part2:', sum2)
    if sum2 not in [8, 13816758796288]:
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
