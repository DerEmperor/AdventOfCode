#!/usr/bin/env python
import os
import sys
import time

original_stdout = sys.stdout


class WrongAnswer(Exception):
    pass


def get_input(test: bool) -> list[tuple[str, int, str]]:
    data = []
    filename = 'inputs_2023/18_test.txt' if test else 'inputs_2023/18.txt'
    with open(filename, 'r') as file:
        input_ = file.readlines()
        for line in input_:
            a, b, c = line.strip().split(' ')
            data.append((a, int(b), c[2:-1]))
    return data


DIRECTIONS = {
    'R': (1, 0),
    'L': (-1, 0),
    'U': (0, -1),
    'D': (0, 1),
}


def part1(data: list[tuple[str, int, str]]) -> int:
    # set up coords
    x, y = 0, 0
    coords = set()
    for dir_, cnt, _ in data:
        dx, dy = DIRECTIONS[dir_]
        for _ in range(cnt):
            x += dx
            y += dy
            coords.add((x, y))

    # fill outside
    min_y = min(c[1] for c in coords) - 1
    max_y = max(c[1] for c in coords) + 1
    min_x = min(c[0] for c in coords) - 1
    max_x = max(c[0] for c in coords) + 1
    x = min_x
    y = min_y
    todo = {(x, y)}
    visited = {(x, y)}
    res = (max_x - min_x + 1) * (max_y - min_y + 1)
    while todo:
        x, y = todo.pop()
        res -= 1
        for dx, dy in DIRECTIONS.values():
            nx, ny = x + dx, y + dy
            if (min_x <= nx <= max_x and min_y <= ny <= max_y and
                    (nx, ny) not in coords and (nx, ny) not in visited):
                todo.add((nx, ny))
                visited.add((nx, ny))
    return res


def lagoon_area(plan: list[tuple[str, int, str]]) -> int:
    """Lagoon size (trench + interior), computed geometrically via the
    shoelace formula and Pick's theorem.  Works for plans whose tiles are far
    too many to ever enumerate with a flood fill."""
    x = y = 0
    verts = [(0, 0)]
    boundary = 0
    for dir_, cnt, _ in plan:
        dx, dy = DIRECTIONS[dir_]
        x += dx * cnt
        y += dy * cnt
        boundary += cnt
        verts.append((x, y))
    # shoelace: area enclosed by the centerline of the trench
    s = sum(verts[i][0] * verts[i + 1][1] - verts[i + 1][0] * verts[i][1]
            for i in range(len(verts) - 1))
    area = abs(s) // 2
    # Pick: area = interior + boundary/2 - 1  =>  lagoon = area + boundary/2 + 1
    return area + boundary // 2 + 1


def part2(data: list[tuple[str, int, str]]) -> int:
    real_data = []
    directions = {'0': 'R', '1': 'D', '2': 'L', '3': 'U'}
    for _, _, val in data:
        dir_ = directions[val[-1]]
        num = int(val[:-1], 16)
        real_data.append((dir_, num, ''))
    return lagoon_area(real_data)


def main(test: bool):
    data = get_input(test)

    sum1 = part1(data)
    sum2 = part2(data)

    sys.stdout = original_stdout  # enable print
    print('part1:', sum1)
    if sum1 not in [62, 48400]:
        raise WrongAnswer('part1')
    print('part2:', sum2)
    if sum2 not in [952408144115, 72811019847283]:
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
