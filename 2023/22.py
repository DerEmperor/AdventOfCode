#!/usr/bin/env python
import os
import sys
import time

original_stdout = sys.stdout


class WrongAnswer(Exception):
    pass


t_coord = tuple[int, int, int]
t_block = tuple[t_coord, t_coord]


def get_input(test: bool) -> list[t_block]:
    data = []
    filename = 'inputs_2023/22_test.txt' if test else 'inputs_2023/22.txt'
    with open(filename, 'r') as file:
        input_ = file.readlines()
        for line in input_:
            a, b = line.strip().split('~')
            a = tuple(int(i) for i in a.split(','))
            b = tuple(int(i) for i in b.split(','))
            data.append((a, b))
    return data


def block_coords(block: t_block) -> list[t_coord]:
    if block[0] == block[1]:
        return [block[0]]
    x, y, z = block[0]
    res = [(x, y, z)]
    dx = 0 if block[0][0] == block[1][0] else 1
    dy = 0 if block[0][1] == block[1][1] else 1
    dz = 0 if block[0][2] == block[1][2] else 1
    while (x, y, z) != block[1]:
        x += dx
        y += dy
        z += dz
        res.append((x, y, z))
    return res


def settle(blocks: list[t_block]) -> list[t_block]:
    """Let all bricks fall straight down until they rest on the ground or on
    top of another brick."""
    heights: dict[tuple[int, int], int] = {}  # column (x, y) -> highest used z
    settled = []
    for block in sorted(blocks, key=lambda b: b[0][2]):
        ground = max(heights.get((x, y), 0) for x, y, _ in block_coords(block))
        dz = block[0][2] - (ground + 1)  # >= 0: bricks never move upwards
        new_block = (
            (block[0][0], block[0][1], block[0][2] - dz),
            (block[1][0], block[1][1], block[1][2] - dz),
        )
        for x, y, z in block_coords(new_block):
            heights[(x, y)] = z
        settled.append(new_block)
    return settled


def get_supports(blocks: list[t_block]) -> list[set[int]]:
    """For every brick, the set of bricks directly below it."""
    # every occupied cube knows which brick it belongs to
    occupied: dict[t_coord, int] = {}
    for i, block in enumerate(blocks):
        for coord in block_coords(block):
            occupied[coord] = i

    supports: list[set[int]] = []
    for block in blocks:
        under = set()
        for x, y, z in block_coords(block):
            if z == block[0][2]:  # bottom layer
                below = occupied.get((x, y, z - 1))
                if below is not None:
                    under.add(below)
        supports.append(under)
    return supports


def part1(blocks: list[t_block]) -> int:
    blocks = settle(blocks)
    supports = get_supports(blocks)
    # a brick is essential if some other brick rests on it and on nothing else
    essential: set[int] = set()
    for under in supports:
        if len(under) == 1:
            essential.update(under)
    return len(blocks) - len(essential)


def part2(blocks: list[t_block]) -> int:
    blocks = settle(blocks)
    supports = get_supports(blocks)

    # reverse mapping: which bricks rest on each brick
    dependents: list[list[int]] = [[] for _ in blocks]
    for i, under in enumerate(supports):
        for j in under:
            dependents[j].append(i)

    total = 0
    for removed in range(len(blocks)):
        # a brick falls once all of its supports are gone; cascade from `removed`
        missing = [len(under) for under in supports]
        queue = [removed]
        gone = {removed}
        fallen = 0
        while queue:
            for dependent in dependents[queue.pop()]:
                if dependent in gone:
                    continue
                missing[dependent] -= 1
                if missing[dependent] == 0:
                    gone.add(dependent)
                    queue.append(dependent)
                    fallen += 1
        total += fallen
    return total


def verify_assumptions(blocks: list[t_block]) -> None:
    for block in blocks:
        assert block[0][0] <= block[1][0], block
        assert block[0][1] <= block[1][1], block
        assert block[0][2] <= block[1][2], block
        same_coord = [block[0][i] == block[1][i] for i in range(3)]
        possible = [
            [True, True, True],
            [False, True, True],
            [True, False, True],
            [True, True, False],
        ]
        assert same_coord in possible, block


def main(test: bool):
    data = get_input(test)
    verify_assumptions(data)

    sum1 = part1(data)
    sum2 = part2(data)

    sys.stdout = original_stdout  # enable print
    print('part1:', sum1)
    if sum1 not in [5, 391]:
        raise WrongAnswer('part1')
    print('part2:', sum2)
    if sum2 not in [7, 69601]:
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
