#!/usr/bin/env python
import os
import sys
import time
from unittest import case

original_stdout = sys.stdout


class WrongAnswer(Exception):
    pass


t_command = tuple[int] | tuple[str, int] | tuple[str, str] | tuple[str]


def get_input(test: bool) -> list[t_command]:
    data: list[t_command] = []
    filename = 'inputs_2026/05_test.txt' if test else 'inputs_2026/05.txt'
    with open(filename, 'r') as file:
        input_ = file.readlines()
        for command in input_[0].strip().split(' '):
            command = command[1:-1]
            if len(command) == 1:
                data.append((int(command),))
            elif command[0] == '*':
                data.append(('*', int(command[1:])))
            elif command[0] == '/':
                data.append(('/', int(command[1:])))
            elif command == 'oct':
                data.append(('oct',))
            elif command == 'bksp':
                data.append(('bksp',))
            else:
                a = command[0]
                b = command[-1]
                data.append((a, b))
    return data


def press_button(num: int, command: t_command) -> int:
    match len(command):
        case 1:
            a: int | str = command[0]
            if isinstance(a, int):
                if num == 0:
                    return a
                return num * 10 + a

            if a == 'oct':
                return int(oct(num)[2:])

            # bksp
            return num // 10
        case 2:
            a, b = command
            if a == '*':
                return num * b

            if a == '/':
                return num // b

            # a -> b
            return int(str(num).replace(a, b))

    assert False, f'{num}, {command}'


def p1_dfs(
        commands: list[t_command],
        depth: int,
        max_depth: int,
        display: int,
) -> set[int]:
    if depth >= max_depth:
        return set()
    res = set()
    for command in commands:
        next_display = press_button(display, command)
        res.add(next_display)
        res |= p1_dfs(commands, depth + 1, max_depth, next_display)

    return res


def part1(commands: list[t_command]) -> int:
    return sum(p1_dfs(commands, 0, 3, 0))


def part2(commands: list[t_command]) -> int:
    visited = set()
    todo = {0}
    while todo:
        display = todo.pop()
        for command in commands:
            next_display = press_button(display, command)
            if next_display not in visited and len(str(next_display)) <= 4:
                visited.add(next_display)
                todo.add(next_display)

    return sum(visited)


def main(test: bool):
    data = get_input(test)

    sum1 = part1(data)
    sum2 = part2(data)

    # sys.stdout = original_stdout  # enable print
    print('part1:', sum1)
    if sum1 not in [4268, 19096]:
        raise WrongAnswer('part1')
    print('part2:', sum2)
    if sum2 not in [35332647, 40829482]:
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
