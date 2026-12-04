#!/usr/bin/env python
import os
import sys
import time

original_stdout = sys.stdout


class WrongAnswer(Exception):
    pass


def get_input(test: bool) -> list[str]:
    data = []
    filename = 'inputs_2020/11_test.txt' if test else 'inputs_2020/11.txt'
    with open(filename, 'r') as file:
        input_ = file.readlines()
        for line in input_:
            data.append(list(line[:-1]))
    return data


DIRECTIONS = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]


def part1(grid: list[list[str]]) -> int:
    change = True
    while change:
        change = False
        next_grid = [['.'] * len(grid[0])]
        for y, row in enumerate(grid[1:-1], 1):
            next_row = ['.']
            for x, c in enumerate(row[1:-1], 1):
                if c == '.':
                    next_row.append('.')
                elif c == 'L':
                    anj_occ = False
                    for dx, dy in DIRECTIONS:
                        if grid[y + dy][x + dx] == '#':
                            anj_occ = True
                            break
                    if anj_occ:
                        next_row.append('L')
                    else:
                        next_row.append('#')
                        change = True
                elif c == '#':
                    occ_cnt = 0
                    for dx, dy in DIRECTIONS:
                        if grid[y + dy][x + dx] == '#':
                            occ_cnt += 1
                    if occ_cnt >= 4:
                        next_row.append('L')
                        change = True
                    else:
                        next_row.append('#')
            next_row.append('.')
            next_grid.append(next_row)
        next_grid.append(['.'] * len(grid[0]))
        grid = next_grid

    # cnt seats
    cnt = 0
    for row in grid:
        for c in row:
            if c == '#':
                cnt += 1
    return cnt


def part2(grid: list[list[str]]) -> int:
    change = True
    max_l = max(len(grid), len(grid[0]))
    while change:
        change = False
        next_grid = [['.'] * len(grid[0])]
        for y, row in enumerate(grid[1:-1], 1):
            next_row = ['.']
            for x, c in enumerate(row[1:-1], 1):
                if c == '.':
                    next_row.append('.')
                elif c == 'L':
                    anj_occ = False
                    for dx, dy in DIRECTIONS:
                        for i in range(1, max_l // 2):
                            nx = x + i * dx
                            ny = y + i * dy
                            if not (1 <= nx < len(grid[0]) - 1 and 1 <= ny < len(grid) - 1):
                                break
                            if grid[ny][nx] == '#':
                                anj_occ = True
                                break
                            if grid[ny][nx]== 'L':
                                break
                        if anj_occ:
                            break

                    if anj_occ:
                        next_row.append('L')
                    else:
                        next_row.append('#')
                        change = True
                elif c == '#':
                    occ_cnt = 0
                    for dx, dy in DIRECTIONS:
                        for i in range(1, max_l // 2):
                            nx = x + i * dx
                            ny = y + i * dy
                            if not (1 <= nx < len(grid[0]) - 1 and 1 <= ny < len(grid) - 1):
                                break
                            if grid[ny][nx] == '#':
                                occ_cnt += 1
                                break
                            if grid[ny][nx] == 'L':
                                break
                    if occ_cnt >= 5:
                        next_row.append('L')
                        change = True
                    else:
                        next_row.append('#')
            next_row.append('.')
            next_grid.append(next_row)
        next_grid.append(['.'] * len(grid[0]))
        grid = next_grid

    # cnt seats
    cnt = 0
    for row in grid:
        for c in row:
            if c == '#':
                cnt += 1
    return cnt


def main(test: bool):
    data = get_input(test)
    grid = [['.'] * (len(data[0]) + 2)]
    for i in range(len(data)):
        grid.append(['.'] + list(data[i]) + ['.'])
    grid.append(['.'] * (len(data[0]) + 2))

    sum1 = part1(grid)
    sum2 = part2(grid)

    # sys.stdout = original_stdout  # enable print
    print('part1:', sum1)
    if sum1 not in [37, 2494]:
        raise WrongAnswer('part1')
    print('part2:', sum2)
    if sum2 not in [26, 2306]:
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
