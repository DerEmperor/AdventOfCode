#!/usr/bin/env python
import os
import sys
import time

original_stdout = sys.stdout


class WrongAnswer(Exception):
    pass


def get_input(test: bool) -> list[str]:
    data = []
    filename = 'inputs_2026/03_test.txt' if test else 'inputs_2026/03.txt'
    with open(filename, 'r') as file:
        input_ = file.readlines()
        for line in input_:
            data.append(line[:-1])
    return data


def part1(data: list[str]) -> int:
    res = 0
    for y, line in enumerate(data[:-1]):
        for x, c in enumerate(line[:-1]):
            if c == '#':
                # search for next #
                for delta in range(1, min(len(data[0]) - x, len(data) - y)):
                    if (data[y][x + delta] == '#' and data[y + delta][x] == '#'
                            and data[y + delta][x + delta] == '#'):
                        res += 1
    return res


def part2(data: list[str]) -> int:
    res = 0
    for y, line in enumerate(data[:-1]):
        for x, c in enumerate(line[:-1]):
            if c == '#':
                # search for next #
                for dx in range(1, len(data[0]) - x):
                    for dy in range(len(data) - y):
                        """
                        .............
                        ....A........
                        ...#.##......
                        ...#...##....
                        ..#......##..
                        ..#........B.
                        .#........#..
                        .#........#..
                        D........#...
                        .##......#...
                        ...##...#....
                        .....##.#....
                        .......C.....
                        """
                        if (
                                # check B
                                data[y + dy][x + dx] == '#' and
                                # check C
                                y + dx < len(data) and 0 <= x - dy
                                and data[y + dx][x - dy] == '#' and
                                # check D
                                y + dx + dy < len(data) and 0 <= x - dy + dx < len(data[0]) and
                                data[y + dx + dy][x - dy + dx] == '#'
                        ):
                            res += 1

    return res


def main(test: bool):
    data = get_input(test)

    sum1 = part1(data)
    sum2 = part2(data)

    sys.stdout = original_stdout  # enable print
    print('part1:', sum1)
    if sum1 not in [1, 340]:
        raise WrongAnswer('part1')
    print('part2:', sum2)
    if sum2 not in [5, 1353]:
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
