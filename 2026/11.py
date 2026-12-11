#!/usr/bin/env python
import re
import sys
import time
from typing import Literal

t_instr = tuple[Literal['+', '-'], int]
t_con = tuple[Literal['>', '<'], int]
t_line = tuple[t_instr, t_con | None]


def get_input(test: bool) -> list[t_line]:
    re_instr = re.compile(r"acc = (\S+) ([+-]) (\S+)(?: if acc ([><]) (-?\d+))?\n")
    data: list[t_line] = []
    filename = 'inputs_2026/11_test.txt' if test else 'inputs_2026/11.txt'
    with open(filename, 'r') as file:
        input_ = file.readlines()
        for line in input_:
            match = re_instr.match(line)
            assert match is not None
            assert len(match.groups()) == 5
            if match.groups()[4] is None:
                x, a, y, _, _ = match.groups()
                con = None
            else:
                x, a, y, b, z = match.groups()
                assert b in ['<', '>']
                b: Literal['>', '<']
                con = (b, int(z))
            if a == '+':
                assert x == 'acc'
                op = ('+', int(y))
            else:
                assert a == '-'
                assert y == 'acc'
                op = ('-', int(x))
            data.append((op, con))

    return data


def part1(lines: list[t_line]) -> int:
    acc = 2026
    for instr, con in lines:
        if con is not None:
            op, val = con
            if op == '>' and acc <= val:
                continue
            elif op == '<' and acc >= val:
                continue
        op, val = instr
        if op == '+':
            acc += val
        else:
            acc = val - acc

    return acc


t_interval = tuple[int, int]


def merge_intervals(intervals: list[t_interval]) -> list[t_interval]:
    intervals.sort()
    merged: list[t_interval] = []
    for left, right in intervals:
        if left > right:
            continue
        if merged and left <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], right))
        else:
            merged.append((left, right))
    return merged


def affine_intervals(
        intervals: list[t_interval],
        op: t_instr,
        value: int,
) -> list[t_interval]:
    if op == '+':
        return [(left - value, right - value) for left, right in intervals]
    return [(value - right, value - left) for left, right in reversed(intervals)]


def filter_intervals(
        intervals: list[t_interval],
        op: Literal['>', '<'],
        value: int,
        negate: bool,
) -> list[t_interval]:
    result: list[t_interval] = []
    for left, right in intervals:
        if op == '>' and not negate:
            left, right = max(left, value + 1), right
        elif op == '<' and not negate:
            left, right = left, min(right, value - 1)
        elif op == '>' and negate:
            left, right = left, min(right, value)
        else:
            left, right = max(left, value), right
        if left <= right:
            result.append((left, right))
    return result


def part2(lines: list[t_line]) -> int:
    # every location ID that currently leads to item 2026, as disjoint closed intervals
    intervals: list[t_interval] = [(2026, 2026)]
    for instr, con in reversed(lines):
        op, value = instr
        if con is None:
            intervals = affine_intervals(intervals, op, value)
            continue
        c_op, c_value = con
        executed = filter_intervals(
            affine_intervals(intervals, op, value), c_op, c_value, False)
        skipped = filter_intervals(intervals, c_op, c_value, True)
        intervals = merge_intervals(executed + skipped)
    return sum(right - left + 1 for left, right in intervals)


def main(test: bool):
    data = get_input(test)

    sum1 = part1(data)
    sum2 = part2(data)

    print('part1:', sum1)
    if sum1 not in [3545, 11308179]:
        print('wrong answer part 1', file=sys.stderr)
        sys.exit(1)
    print('part2:', sum2)
    if sum2 not in [40, ]:
        print('wrong answer part 2', file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    startTime = time.time()

    try:
        print('Test')
        main(True)
        print('real')
        main(False)

    finally:
        executionTime = (time.time() - startTime)

        if executionTime < 60:
            print(f'Execution time: {round(executionTime * 1000, 3)}  ms')
        else:
            print(f'Execution time: {round(executionTime, 3)} s')
