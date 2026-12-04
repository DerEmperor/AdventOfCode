#!/usr/bin/env python
import os
import sys
import time

original_stdout = sys.stdout


class WrongAnswer(Exception):
    pass


def get_input(test: bool) -> list[tuple[str, int]]:
    data: list[tuple[str, int]] = []
    filename = 'inputs_2020/08_test.txt' if test else 'inputs_2020/08.txt'
    with open(filename, 'r') as file:
        input_ = file.readlines()
        for line in input_:
            a, b = line.strip().split(' ')
            data.append((a, int(b)))
    return data


def part1(instructions: list[tuple[str, int]]) -> tuple[bool, int]:
    idx = 0
    acc = 0
    visited: set[int] = set()
    while True:
        if idx in visited:
            return True, acc
        visited.add(idx)
        if idx == len(instructions):
            return False, acc
        instr, val = instructions[idx]
        if instr == 'nop':
            idx += 1
        elif instr == 'jmp':
            idx = idx + val
        elif instr == 'acc':
            acc += val
            idx += 1


def part2(instructions: list[tuple[str, int]]) -> int:
    for idx in range(len(instructions)):
        orig = instructions[idx]
        instr, val = orig
        if instr == 'jmp':
            instructions[idx] = ('nop', val)
        elif instr == 'nop':
            instructions[idx] = ('jmp', val)
        else:
            continue
        try:
            looped, acc = part1(instructions)
        except IndexError:
            continue
        finally:
            instructions[idx] = orig
        if not looped:
            return acc
    assert False


def main(test: bool):
    data = get_input(test)

    _, sum1 = part1(data)
    sum2 = part2(data)

    # sys.stdout = original_stdout  # enable print
    print('part1:', sum1)
    if sum1 not in [5, 1727]:
        raise WrongAnswer('part1')
    print('part2:', sum2)
    if sum2 not in [8, 552]:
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
