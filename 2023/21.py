#!/usr/bin/env python
import os
import sys
import time
from collections import deque

original_stdout = sys.stdout


class WrongAnswer(Exception):
    pass


def get_input(test: bool) -> list[str]:
    data = []
    filename = 'inputs_2023/21_test.txt' if test else 'inputs_2023/21.txt'
    with open(filename, 'r') as file:
        input_ = file.readlines()
        for line in input_:
            data.append(line[:-1])
    return data


def part1(data: list[str], max_steps: int) -> int:
    # one BFS gives the shortest distance from the start to every garden plot
    start = find_start(data)
    dist = {start: 0}
    todo = deque([start])
    while todo:
        x, y = todo.popleft()
        for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            nx, ny = x + dx, y + dy
            if (0 <= nx < len(data[0]) and 0 <= ny < len(data)
                    and data[ny][nx] != '#' and (nx, ny) not in dist):
                dist[(nx, ny)] = dist[(x, y)] + 1
                todo.append((nx, ny))
    # a plot is reachable in exactly max_steps moves iff its shortest distance
    # is small enough and the difference is even (spare moves are spent by
    # walking back and forth)
    return sum(1 for d in dist.values()
               if d <= max_steps and (max_steps - d) % 2 == 0)


def find_start(data: list[str]) -> tuple[int, int]:
    for y, line in enumerate(data):
        for x, c in enumerate(line):
            if c == 'S':
                return x, y
    assert False


def part2(data: list[str]) -> int:
    # The map repeats infinitely.  For the real input the start sits in the
    # exact centre of a square, odd-sized map and the target is
    #     steps = k_target * size + size // 2   (k_target = 202300).
    # The number of reachable plots at those step counts is a quadratic in k,
    # so simulate k = 0, 1, 2 and extrapolate.
    steps = 26_501_365
    size = len(data)
    half = size // 2
    if (steps - half) % size != 0:
        return 0  # not the real puzzle's structure (e.g. the small example)
    k_target = (steps - half) // size

    # tile the map 7x7: enough room for the largest simulated count (half + 2 * size)
    tiles = 3
    rows = [line * (2 * tiles + 1) for _ in range(2 * tiles + 1) for line in data]
    sx, sy = find_start(data)
    start = (tiles * size + sx, tiles * size + sy)

    # one BFS on the tiled map gives the shortest distance to every plot
    dist = {start: 0}
    todo = deque([start])
    while todo:
        x, y = todo.popleft()
        for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            nx, ny = x + dx, y + dy
            if (0 <= nx < len(rows[0]) and 0 <= ny < len(rows)
                    and rows[ny][nx] != '#' and (nx, ny) not in dist):
                dist[(nx, ny)] = dist[(x, y)] + 1
                todo.append((nx, ny))

    def count_at(n: int) -> int:
        return sum(1 for d in dist.values() if d <= n and (n - d) % 2 == 0)

    f0 = count_at(half)
    f1 = count_at(half + size)
    f2 = count_at(half + 2 * size)
    # Newton form of the quadratic through (0, f0), (1, f1), (2, f2)
    d1 = f1 - f0
    d2 = f2 - 2 * f1 + f0
    return f0 + k_target * d1 + k_target * (k_target - 1) // 2 * d2


def main(test: bool):
    data = get_input(test)

    sum1 = part1(data, 6 if test else 64)
    sum2 = part2(data)

    sys.stdout = original_stdout  # enable print
    print('part1:', sum1)
    if sum1 not in [16, 3722]:
        raise WrongAnswer('part1')
    print('part2:', sum2)
    if sum2 not in [0, 614864614526014]:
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
