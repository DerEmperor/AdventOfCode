#!/usr/bin/env python
import os
import sys
import time
from typing import NamedTuple

original_stdout = sys.stdout


class WrongAnswer(Exception):
    pass


class Part(NamedTuple):
    x: int
    m: int
    a: int
    s: int


def get_input(test: bool) -> tuple[dict[str, list[str | tuple[str, str, int, str]]], list[Part]]:
    filename = 'inputs_2023/19_test.txt' if test else 'inputs_2023/19.txt'
    with open(filename, 'r') as file:
        workflows: dict[str, list[str | tuple[str, str, int, str]]] = {}
        for line in file:
            if line == '\n':
                break

            name, rules_raw = line.strip().split('{')
            rules_raw = rules_raw[:-1].split(',')
            rules = []
            for rule in rules_raw:
                if ':' in rule:
                    a, b = rule.split(':')
                    x = a[0]
                    op = a[1]
                    y = int(a[2:])
                    rules.append((x, op, y, b))
                else:
                    rules.append(rule)
            workflows[name] = rules

        parts = []
        for line in file:
            x, m, a, s = [int(x[2:]) for x in line[1:-2].split(',')]
            parts.append(Part(x, m, a, s))
    return workflows, parts


def part_accepted(
        workflows: dict[str, list[str | tuple[str, str, int, str]]],
        part: Part,
        workflow_name: str,
) -> bool:
    rules = workflows[workflow_name]
    for rule in rules:
        if isinstance(rule, str):
            if rule == 'A':
                return True
            elif rule == 'R':
                return False
            else:
                return part_accepted(workflows, part, rule)
        else:
            name, op, y, res = rule
            x = getattr(part, name)
            if (op == '<' and x < y) or (op == '>' and x > y):
                if res == 'A':
                    return True
                elif res == 'R':
                    return False
                else:
                    return part_accepted(workflows, part, res)
    assert False


def part1(workflows: dict[str, list[str | tuple[str, str, int, str]]], parts: list[Part]) -> int:
    res = 0
    for part in parts:
        if part_accepted(workflows, part, 'in'):
            res += sum(part)
    return res


def count_accepted(
        workflows: dict[str, list[str | tuple[str, str, int, str]]],
        ranges: dict[str, tuple[int, int]],
        workflow_name: str,
) -> int:
    # count the rating combinations inside `ranges` that end up accepted,
    # by walking the rules and splitting one rating interval per condition
    if any(lo > hi for lo, hi in ranges.values()):
        return 0  # empty range
    if workflow_name == 'A':
        res = 1
        for lo, hi in ranges.values():
            res *= hi - lo + 1
        return res
    if workflow_name == 'R':
        return 0
    total = 0
    for rule in workflows[workflow_name]:
        if isinstance(rule, str):
            total += count_accepted(workflows, ranges, rule)
        else:
            name, op, y, target = rule
            lo, hi = ranges[name]
            if op == '<':
                inside = (lo, min(hi, y - 1))   # rating satisfies x < y
                outside = (max(lo, y), hi)      # rest for the next rule
            else:
                inside = (max(lo, y + 1), hi)   # rating satisfies x > y
                outside = (lo, min(hi, y))      # rest for the next rule
            inside_ranges = ranges.copy()
            inside_ranges[name] = inside
            total += count_accepted(workflows, inside_ranges, target)
            ranges = ranges.copy()
            ranges[name] = outside
    return total


def part2(workflows: dict[str, list[str | tuple[str, str, int, str]]], parts: list[Part]) -> int:
    ranges = {'x': (1, 4000), 'm': (1, 4000), 'a': (1, 4000), 's': (1, 4000)}
    return count_accepted(workflows, ranges, 'in')


def main(test: bool):
    workflows, parts = get_input(test)

    sum1 = part1(workflows, parts)
    sum2 = part2(workflows, parts)

    sys.stdout = original_stdout  # enable print
    print('part1:', sum1)
    if sum1 not in [19114, 376008]:
        raise WrongAnswer('part1')
    print('part2:', sum2)
    if sum2 not in [167409079868000, 124078207789312]:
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
