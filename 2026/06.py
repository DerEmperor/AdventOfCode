#!/usr/bin/env python
import os
import sys
import time
from collections import defaultdict
from copy import deepcopy

original_stdout = sys.stdout


class WrongAnswer(Exception):
    pass


def get_input(test: bool) -> dict[int, set[int]]:
    data = []
    filename = 'inputs_2026/06_test.txt' if test else 'inputs_2026/06.txt'
    with open(filename, 'r') as file:
        input_ = file.readlines()
        for line in input_:
            a, bs = line.strip().split('-')
            row = bs.split(',')
            row.insert(0, a)
            row = list(map(int, row))
            data.append(row)
    lights: dict[int, set[int]] = defaultdict(set)
    for row in data:
        a = row[0]
        bs = set(row[1:])
        for b in bs:
            lights[a].add(b)
            lights[b].add(a)
    lights = dict(lights)
    return lights


def part1(lights: dict[int, set[int]]) -> int:
    """remove out lights until only 1 is left"""
    lights = deepcopy(lights)
    while len(lights) > 1:
        remove = set()
        for a, bs in lights.items():
            if len(bs) < 4:
                remove.add(a)
        for a in remove:
            del lights[a]
        if len(lights) == 1:
            return list(lights.keys())[0]
        for k in list(lights.keys()):
            lights[k] -= remove
            if len(lights[k]) == 0:
                del lights[k]

    assert False


def get_corner(lights: dict[int, set[int]]) -> int:
    for k, v in lights.items():
        if len(v) == 2:
            return k
    assert False


def get_fake_coords(
        lights: dict[int, set[int]],
        corner: int,
) -> dict[int, tuple[int, int]]:
    # BFS from the corner; layer d is the diagonal with fake x + y == d
    layers: list[list[int]] = [[corner]]
    dist: dict[int, int] = {corner: 0}
    while True:
        next_layer: list[int] = []
        for pos in layers[-1]:
            for n_pos in lights[pos]:
                if n_pos not in dist:
                    dist[n_pos] = len(layers)
                    next_layer.append(n_pos)
        if not next_layer:
            break
        layers.append(next_layer)

    coords: dict[int, tuple[int, int]] = {corner: (0, 0)}
    first, second = sorted(lights[corner])
    coords[first] = (1, 0)
    coords[second] = (0, 1)

    for d in range(2, len(layers)):
        for light in layers[d]:
            # neighbours one step closer to the corner (the cells left/below)
            below = [coords[n] for n in lights[light] if dist[n] == d - 1]
            if len(below) == 2:
                # interior diagonal cell: above both of them
                coords[light] = (
                    max(p[0] for p in below),
                    max(p[1] for p in below),
                )
            elif len(below) == 1:
                # on the x or y axis: keep walking along it
                x, y = below[0]
                coords[light] = (x + 1, 0) if y == 0 else (0, y + 1)
            else:
                assert False, f'{light}, {below}'

    return coords


# the 8 rotations/reflections of the square, as 2x2 integer matrices
ORIENTATIONS = (
    (1, 0, 0, 1), (-1, 0, 0, 1), (1, 0, 0, -1), (-1, 0, 0, -1),
    (0, 1, 1, 0), (0, -1, 1, 0), (0, 1, -1, 0), (0, -1, -1, 0),
)


def apply_orientation(
        orientation: tuple[int, int, int, int],
        pos: tuple[int, int],
) -> tuple[int, int]:
    a, b, c, d = orientation
    return a * pos[0] + b * pos[1], c * pos[0] + d * pos[1]


def part2(
        lights: dict[int, set[int]],
        id1: tuple[int, int],
        id2: tuple[int, int],
        id3: tuple[int, int],
        goal: int,
) -> str:
    corner = get_corner(lights)
    fake_coords = get_fake_coords(lights, corner)

    # fake_coords is the correct grid up to one of the 8 rotations/reflections.
    # the three anchor lights pick the right one; the rest is a translation.
    for orientation in ORIENTATIONS:
        moved1 = apply_orientation(orientation, fake_coords[1])
        offset = (id1[0] - moved1[0], id1[1] - moved1[1])
        moved2 = apply_orientation(orientation, fake_coords[2])
        moved3 = apply_orientation(orientation, fake_coords[3])
        if (moved2[0] + offset[0], moved2[1] + offset[1]) != id2:
            continue
        if (moved3[0] + offset[0], moved3[1] + offset[1]) != id3:
            continue
        x, y = apply_orientation(orientation, fake_coords[goal])
        return f'{x + offset[0]},{y + offset[1]}'

    assert False, 'no orientation matches the three anchor lights'


def main(test: bool):
    data = get_input(test)
    sum1 = part1(data)
    id1 = (11, 20) if test else (47, 30)
    id2 = (10, 22) if test else (29, 59)
    id3 = (12, 20) if test else (56, 35)
    goal = 7 if test else 2026
    sum2 = part2(data, id1, id2, id3, goal)

    # sys.stdout = original_stdout  # enable print
    print('part1:', sum1)
    if sum1 not in [6, 827]:
        raise WrongAnswer('part1')
    print('part2:', sum2)
    if sum2 not in ['12,22', '43,36']:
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
