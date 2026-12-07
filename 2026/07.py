#!/usr/bin/env python
import os
import re
import sys
import time
from typing import Literal

from z3 import Int, Solver, sat

original_stdout = sys.stdout


class WrongAnswer(Exception):
    pass


t_c = tuple[int, int]
t_instr = (tuple[Literal['a'], str, t_c] |
           tuple[Literal['f'], str, str, t_c] |
           tuple[Literal['b'], str, str, str])


def get_input(test: bool) -> list[t_instr]:
    data: list[t_instr] = []
    re_at = re.compile(r"([A-Z]+) is at ([+-]?\d+),([+-]?\d+)\n")
    re_from = re.compile(r"([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)\n")
    re_bt = re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)\n")
    filename = 'inputs_2026/07_test.txt' if test else 'inputs_2026/07.txt'
    with open(filename, 'r') as file:
        input_ = file.readlines()
        for line in input_:
            if 'at' in line:
                a, b, c = re_at.fullmatch(line).groups()
                data.append(('a', a, (int(b), int(c))))
            elif 'from' in line:
                a, b, c, d = re_from.fullmatch(line).groups()
                data.append(('f', a, d, (int(b), int(c))))
            elif 'between' in line:
                a, b, c = re_bt.fullmatch(line).groups()
                data.append(('b', a, b, c))
            else:
                assert False

    return data


def as_lookup(instructions: list[t_instr]) -> dict[str, t_instr]:
    # every definition of a name agrees, so part 1 can keep just one of them
    return {instr[1]: instr for instr in instructions}


def p1_helper(instructions: dict[str, t_instr], point: str) -> t_c:
    instr = instructions[point]
    type_instr = instr[0]
    match type_instr:
        case 'a':
            _, _, coord = instr
            return coord
        case 'f':
            _, _, other_point, delta = instr
            c_other = p1_helper(instructions, other_point)
            coord = (c_other[0] + delta[0], c_other[1] + delta[1])
            instructions[point] = ('a', point, coord)
            return coord
        case 'b':
            _, _, b, c = instr
            c_b = p1_helper(instructions, b)
            c_c = p1_helper(instructions, c)
            coord = ((c_b[0] + c_c[0]) // 2, (c_b[1] + c_c[1]) // 2)
            instructions[point] = ('a', point, coord)
            return coord
    assert False

def solve(instructions: dict[str, t_instr], point: str) -> str:
    p1_helper(instructions, point)
    a, _, c = instructions[point]
    assert a == 'a'
    return f'{c[0]},{c[1]}'

def part1(instructions: list[t_instr]) -> str:
    return solve(as_lookup(instructions), 'SHOVEL')

def solve_system(instructions: list[t_instr], target: str) -> str:
    # union-find: only the instructions connected to `target` matter
    parent: dict[str, str] = {}

    def find(name: str) -> str:
        parent.setdefault(name, name)
        while parent[name] != name:
            parent[name] = parent[parent[name]]
            name = parent[name]
        return name

    def union(a: str, b: str) -> None:
        root_a, root_b = find(a), find(b)
        if root_a != root_b:
            parent[root_a] = root_b

    for instr in instructions:
        find(instr[1])
        if instr[0] == 'f':
            union(instr[1], instr[2])
        elif instr[0] == 'b':
            union(instr[1], instr[2])
            union(instr[1], instr[3])

    root = find(target)
    component = {name for name in parent if find(name) == root}

    x = {name: Int(f'x_{name}') for name in component}
    y = {name: Int(f'y_{name}') for name in component}
    solver = Solver()

    for instr in instructions:
        if instr[1] not in component:
            continue
        if instr[0] == 'a':
            _, name, (cx, cy) = instr
            solver.add(x[name] == cx, y[name] == cy)
        elif instr[0] == 'f':
            _, name, other, (dx, dy) = instr
            solver.add(x[name] - x[other] == dx)
            solver.add(y[name] - y[other] == dy)
        else:
            _, name, b, c = instr
            solver.add(2 * x[name] - x[b] - x[c] == 0)
            solver.add(2 * y[name] - y[b] - y[c] == 0)

    assert solver.check() == sat
    model = solver.model()
    return f'{model.eval(x[target]).as_long()},{model.eval(y[target]).as_long()}'

def part2(instructions: list[t_instr]) -> str:
    return solve_system(instructions, 'X')

def main(test: bool):
    data = get_input(test)

    sum1 = part1(data)
    if test:
        sum2 = 'NA'
    else:
        sum2 = part2(data)

    # sys.stdout = original_stdout  # enable print
    print('part1:', sum1)
    if sum1 not in ['10185,13797', '14770,18422']:
        raise WrongAnswer('part1')
    print('part2:', sum2)
    if sum2 not in ['NA', '10783,16349']:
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
