#!/usr/bin/env python
import os
import sys
import time

original_stdout = sys.stdout


class WrongAnswer(Exception):
    pass


def get_input(test: bool) -> list[str]:
    data = []
    filename = 'inputs_2023/16_test.txt' if test else 'inputs_2023/16.txt'
    with open(filename, 'r') as file:
        input_ = file.readlines()
        for line in input_:
            data.append(line[:-1])
    return data


DELTA = {
    '>': (1, 0),
    '<': (-1, 0),
    '^': (0, -1),
    'v': (0, 1),
}
MIRROR = {
    '/': {'>': '^', '<': 'v', '^': '>', 'v': '<'},
    '\\': {'>': 'v', '<': '^', '^': '<', 'v': '>'},
}


def run(data: list[str], x: int, y: int, direction: str) -> int:
    start = x, y, direction
    queue = [start]
    visited = {start}
    while queue:
        x, y, direction = queue.pop()
        dx, dy = DELTA[direction]
        next_steps = []
        if data[y][x] == '.':
            next_steps.append((x + dx, y + dy, direction))
        elif data[y][x] in '\\/':
            new_direction = MIRROR[data[y][x]][direction]
            dx, dy = DELTA[new_direction]
            next_steps.append((x + dx, y + dy, new_direction))
        elif data[y][x] == '-' and direction in '<>':
            next_steps.append((x + dx, y + dy, direction))
        elif data[y][x] == '|' and direction in '^v':
            next_steps.append((x + dx, y + dy, direction))
        else:
            for m in '\\/':
                new_direction = MIRROR[m][direction]
                dx, dy = DELTA[new_direction]
                next_steps.append((x + dx, y + dy, new_direction))

        for next_step in next_steps:
            nx, ny, _ = next_step
            if 0 <= ny < len(data) and 0 <= nx < len(data[0]) and next_step not in visited:
                queue.append(next_step)
                visited.add(next_step)

    visited = set((x, y) for x, y, _ in visited)
    return len(visited)


def part1(data: list[str]) -> int:
    return run(data, 0, 0, '>')


def part2(data: list[str]) -> int:
    res = 0
    for x in range(len(data[0])):
        top = run(data, x, 0, 'v')
        bottom = run(data, x, len(data) - 1, '^')
        res = max(top, bottom, res)
    for y in range(len(data)):
        left = run(data, 0, y, '>')
        right = run(data, len(data[0]) - 1, y, '<')
        res = max(left, right, res)

    return res


def main(test: bool):
    data = get_input(test)

    sum1 = part1(data)
    sum2 = part2(data)

    sys.stdout = original_stdout  # enable print
    print('part1:', sum1)
    if sum1 not in [46, 8146]:
        raise WrongAnswer('part1')
    print('part2:', sum2)
    if sum2 not in [51, ]:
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
