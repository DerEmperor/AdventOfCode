#!/usr/bin/env python
import os
import sys
import time
from heapq import heappop, heappush

original_stdout = sys.stdout


class WrongAnswer(Exception):
    pass


def get_input(test: bool) -> list[list[int]]:
    data = []
    filename = 'inputs_2023/17_test.txt' if test else 'inputs_2023/17.txt'
    with open(filename, 'r') as file:
        input_ = file.readlines()
        for line in input_:
            data.append([int(c) for c in line[:-1]])
    return data


def solve(data: list[list[int]], min_straight:int, max_straight:int) -> int:
    start = 0, 0, 0, ' ', 0
    todo = [start]
    done = set()
    goal = (len(data[0]) - 1, len(data) - 1)
    while todo:
        heat_loss, x, y, dir_, dir_cnt = heappop(todo)
        if (x, y, dir_, dir_cnt) in done:
            continue  # a cheaper path to this state was already processed
        done.add((x, y, dir_, dir_cnt))
        if (x, y) == goal and dir_cnt >= min_straight:
            return heat_loss
        directions = [(1, 0, '>', '<'), (-1, 0, '<', '>'), (0, 1, 'v', '^'), (0, -1, '^', 'v')]
        for dx, dy, new_dir, forbidden_dir in directions:
            if dir_ == forbidden_dir:
                continue  # no 180 degree turns
            new_dir_cnt = dir_cnt + 1 if new_dir == dir_ else 1
            if new_dir_cnt > max_straight:
                continue  # at most max_straight blocks in the same direction
            if dir_ != ' ' and dir_cnt < min_straight:
                # we must continue in the same direction
                if new_dir != dir_:
                    continue
            new_x = x + dx
            new_y = y + dy
            if 0 <= new_x < len(data[0]) and 0 <= new_y < len(data):
                # heat is counted when entering a tile
                new_heat_loss = heat_loss + data[new_y][new_x]
                heappush(todo, (new_heat_loss, new_x, new_y, new_dir, new_dir_cnt))

    return -1




def main(test: bool):
    data = get_input(test)

    sum1 = solve(data, 0, 3)
    sum2 = solve(data, 4, 10)

    sys.stdout = original_stdout  # enable print
    print('part1:', sum1)
    if sum1 not in [102, 1013]:
        raise WrongAnswer('part1')
    print('part2:', sum2)
    if sum2 not in [94, 1215]:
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
