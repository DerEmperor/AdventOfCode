#!/usr/bin/env python
import os
import re
import sys
import time
from collections import defaultdict

original_stdout = sys.stdout


class WrongAnswer(Exception):
    pass


def get_input(test: bool) -> list[list[str | int]]:
    re_bags = re.compile(r'(\d+) (.+) bags?')
    data = []
    filename = 'inputs_2020/07_test.txt' if test else 'inputs_2020/07.txt'
    with open(filename, 'r') as file:
        input_ = file.readlines()
        for line in input_:
            a, b = line.strip().split(' bags contain ')
            row = [a]
            if b != 'no other bags.':
                bags = b[:-1].split(', ')
                for bag in bags:
                    num, cur_bag = re_bags.fullmatch(bag).groups()
                    row.append(int(num))
                    row.append(cur_bag)
            data.append(row)
    return data


def walk(inside_bags: dict[str, list[str]], color: str) -> set[str]:
    outers = inside_bags[color]
    res = set(outers)
    for outer in outers:
        res |= walk(inside_bags, outer)
    return res


def part1(bags_list: list[list[str | int]]) -> int:
    inside_bags: dict[str, list[str]] = defaultdict(list)
    for row in bags_list:
        outer = row[0]
        assert isinstance(outer, str)
        for inner in row[2::2]:
            assert isinstance(inner, str)
            inside_bags[inner].append(outer)
    return len(walk(inside_bags, 'shiny gold'))


def walk2(bags: dict[str, list[tuple[int, str]]], color: str) -> int:
    inners = bags[color]
    if not inners:
        return 0
    res = 0
    for num, inner in inners:
        res += num * walk2(bags, inner) + num
    return res


def part2(bags_list: list[list[str | int]]) -> int:
    bags: dict[str, list[tuple[int, str]]] = defaultdict(list)
    for row in bags_list:
        outer = row[0]
        assert isinstance(outer, str)
        for i in range(1, len(row), 2):
            num = row[i]
            assert isinstance(num, int)
            inner = row[i + 1]
            assert isinstance(inner, str)
            bags[outer].append((num, inner))
    return walk2(bags, 'shiny gold')


def main(test: bool):
    data = get_input(test)

    sum1 = part1(data)
    sum2 = part2(data)

    # sys.stdout = original_stdout  # enable print
    print('part1:', sum1)
    if sum1 not in [4, 144]:
        raise WrongAnswer('part1')
    print('part2:', sum2)
    if sum2 not in [32, ]:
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
