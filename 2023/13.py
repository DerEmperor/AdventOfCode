#!/usr/bin/env python
import os
import sys
import time

original_stdout = sys.stdout


class WrongAnswer(Exception):
    pass


def get_input(test: bool) -> list[list[str]]:
    data = [[]]
    filename = 'inputs_2023/13_test.txt' if test else 'inputs_2023/13.txt'
    with open(filename, 'r') as file:
        for line in file:
            if line == '\n':
                data.append([])
                continue
            data[-1].append(line[:-1])
    return data


def get_reflections(pattern: list[str]) -> list[int]:
    res = []
    # x direction
    len_p = len(pattern[0])  # len pattern
    for x in range(len_p - 1):
        len_r = min(x + 1, len_p - x - 1)  # len reflection
        reflection = True
        for line in pattern:
            if not all([line[x - i] == line[x + i + 1] for i in range(len_r)]):
                # no reflection
                reflection = False
                break
        if reflection:
            res.append(x + 1)

    # y direction
    len_p = len(pattern)  # len pattern
    for y in range(len_p - 1):
        len_r = min(y + 1, len_p - y - 1)  # len reflection
        reflection = True
        for x in range(len(pattern[0])):
            if not all([pattern[y - i][x] == pattern[y + i + 1][x] for i in range(len_r)]):
                # no reflection
                reflection = False
                break
        if reflection:
            res.append((y + 1) * 100)
    return res


def get_reflection(pattern: list[str]) -> int:
    reflections = get_reflections(pattern)
    return reflections[0] if reflections else -1


def part1(data: list[list[str]]) -> int:
    res = 0
    for pattern in data:
        tmp = get_reflection(pattern)
        assert tmp > 0
        res += tmp
    return res


def replace(old: str, idx: int, repl: str) -> str:
    return old[:idx] + repl + old[idx + 1:]


def part2(data: list[list[str]]) -> int:
    res = 0
    for pattern in data:
        original = get_reflection(pattern)  # mirror of the unsmudged pattern
        found = False
        for y in range(len(pattern)):
            for x in range(len(pattern[0])):
                c = pattern[y][x]
                repl = '.' if c == '#' else '#'
                pattern[y] = replace(pattern[y], x, repl)
                # Fixing the smudge creates a *new* mirror.  The old mirror
                # often survives the fix, so collect all mirrors of the
                # flipped pattern and ignore the original one.
                new = [r for r in get_reflections(pattern) if r != original]
                pattern[y] = replace(pattern[y], x, c)  # undo the flip
                if new:
                    assert len(new) == 1
                    res += new[0]
                    found = True
                    break
            if found:
                break
        assert found
    return res


def main(test: bool):
    data = get_input(test)

    sum1 = part1(data)
    sum2 = part2(data)

    sys.stdout = original_stdout  # enable print
    print('part1:', sum1)
    if sum1 not in [405, 33975]:
        raise WrongAnswer('part1')
    print('part2:', sum2)
    if sum2 not in [400, 29083]:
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
