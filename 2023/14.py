#!/usr/bin/env python
import os
import sys
import time
from copy import deepcopy
from enum import Enum

original_stdout = sys.stdout


class WrongAnswer(Exception):
    pass


class Cell(Enum):
    CUBE = '#'
    SPHERE = 'O'
    EMPTY = '.'


def get_input(test: bool) -> list[list[Cell]]:
    data = []
    filename = 'inputs_2023/14_test.txt' if test else 'inputs_2023/14.txt'
    with open(filename, 'r') as file:
        input_ = file.readlines()
        for line in input_:
            row = [Cell(c) for c in line.strip()]
            data.append(row)
    return data


def tilt_n(data: list[list[Cell]]) -> list[list[Cell]]:
    for y in range(len(data)):
        for x in range(len(data[y])):
            if data[y][x] == Cell.SPHERE:
                ny = y
                while ny > 0 and data[ny-1][x] == Cell.EMPTY:
                    ny -= 1
                data[y][x] = Cell.EMPTY
                data[ny][x] = Cell.SPHERE

    return data


def tilt_s(data: list[list[Cell]]) -> list[list[Cell]]:
    for y in range(len(data) - 1, -1, -1):
        for x in range(len(data[y])):
            if data[y][x] == Cell.SPHERE:
                ny = y + 1
                while ny < len(data) and data[ny][x] == Cell.EMPTY:
                    ny += 1
                data[y][x] = Cell.EMPTY
                data[ny - 1][x] = Cell.SPHERE

    return data


def tilt_w(data: list[list[Cell]]) -> list[list[Cell]]:
    for x in range(len(data[0])):
        for y in range(len(data)):
            if data[y][x] == Cell.SPHERE:
                nx = x - 1
                while nx >= 0 and data[y][nx] == Cell.EMPTY:
                    nx -= 1
                data[y][x] = Cell.EMPTY
                data[y][nx + 1] = Cell.SPHERE
    return data

def tilt_e(data: list[list[Cell]]) -> list[list[Cell]]:
    for x in range(len(data[0]) - 1, -1, -1):
        for y in range(len(data)):
            if data[y][x] == Cell.SPHERE:
                nx = x + 1
                while nx < len(data[0]) and data[y][nx] == Cell.EMPTY:
                    nx += 1
                data[y][x] = Cell.EMPTY
                data[y][nx - 1] = Cell.SPHERE
    return data


def part1(data: list[list[Cell]]) -> int:
    data = tilt_n(data)
    # calc score
    res = 0
    factor = len(data)
    for y in range(len(data)):
        for x in range(len(data[y])):
            if data[y][x] == Cell.SPHERE:
                res += factor
        factor -= 1
    return res

def part2(data: list[list[Cell]]) -> int:
    cycles = 1_000_000_000
    seen = {}
    states = []
    for i in range(cycles):
        key = tuple(tuple(row) for row in data)
        if key in seen:
            # the states repeat from here on; jump straight to the last cycle
            period = i - seen[key]
            remaining = (cycles - seen[key]) % period
            data = states[seen[key] + remaining]
            break
        seen[key] = i
        states.append(key)
        data = tilt_n(data)
        data = tilt_w(data)
        data = tilt_s(data)
        data = tilt_e(data)
    # calc score
    res = 0
    factor = len(data)
    for y in range(len(data)):
        for x in range(len(data[y])):
            if data[y][x] == Cell.SPHERE:
                res += factor
        factor -= 1
    return res


def main(test: bool):
    data = get_input(test)

    sum1 = part1(deepcopy(data))
    sum2 = part2(data)

    sys.stdout = original_stdout  # enable print
    print('part1:', sum1)
    if sum1 not in [136, 109755]:
        raise WrongAnswer('part1')
    print('part2:', sum2)
    if sum2 not in [64, 90928]:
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
