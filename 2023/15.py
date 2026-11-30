#!/usr/bin/env python
import os
import sys
import time
from collections import defaultdict

original_stdout = sys.stdout


class WrongAnswer(Exception):
    pass


def get_input(test: bool) -> list[str]:
    filename = 'inputs_2023/15_test.txt' if test else 'inputs_2023/15.txt'
    with open(filename, 'r') as file:
        input_ = file.readlines()
        data = input_[0].strip().split(',')
    return data


def aoc_hash(val: str) -> int:
    res = 0
    for c in val:
        res = (res + ord(c)) * 17 % 256
    return res


def part1(data: list[str]) -> int:
    return sum(map(aoc_hash, data))


def part2(data: list[str]) -> int:
    boxes: dict[int, list[tuple[str, str]]] = defaultdict(list)
    # run instructions
    for instr in data:
        if instr[-1] == '-':
            label = instr[:-1]
            box = boxes[aoc_hash(label)]
            for i in range(len(box)):
                if box[i][0] == label:
                    box.pop(i)
                    break
        else:
            label = instr[:-2]
            focal = instr[-1]
            box = boxes[aoc_hash(label)]
            replaced = False
            for i in range(len(box)):
                if box[i][0] == label:
                    box[i] = (label, focal)
                    replaced = True
                    break
            if not replaced:
                box.append((label, focal))

    # calc res
    res = 0
    for box_idx, box in boxes.items():
        for lens_idx, (_, focal) in enumerate(box, 1):
            res += (box_idx + 1) * lens_idx * int(focal)
    return res


def main(test: bool):
    data = get_input(test)

    sum1 = part1(data)
    sum2 = part2(data)

    sys.stdout = original_stdout  # enable print
    print('part1:', sum1)
    if sum1 not in [1320, 512283]:
        raise WrongAnswer('part1')
    print('part2:', sum2)
    if sum2 not in [145, 215827]:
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
