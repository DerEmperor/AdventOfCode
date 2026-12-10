#!/usr/bin/env python
import sys
import time
from collections import deque
from heapq import heappop, heappush


def get_input(test: bool) -> list[list[str]]:
    data: list[list[str]] = [[]]
    filename = 'inputs_2026/10_test.txt' if test else 'inputs_2026/10.txt'
    with open(filename, 'r') as file:
        input_ = file.readlines()
        for line in input_:
            if line == '\n':
                data.append([])
                continue
            data[-1].append(line[:-1])
    return data


def part1_bfs(region: list[str], x: int, y: int) -> int:
    todo: set[tuple[int, int]] = {(x, y)}
    visited: set[tuple[int, int]] = {(x, y)}
    cnt = 1
    while todo:
        new_todo: set[tuple[int, int]] = set()
        for x, y in todo:
            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nx, ny = x + dx, y + dy
                match region[ny][nx]:
                    case '.':
                        if (nx, ny) not in visited:
                            new_todo.add((nx, ny))
                            visited.add((nx, ny))
                    case 'S':
                        return cnt
                    case _:
                        pass
        cnt += 1
        todo = new_todo

    assert False


def part1(data: list[list[str]]) -> int:
    res = 1
    for region in data:
        cnt = 0
        for x in [x for x, c in enumerate(region[1]) if c == '@']:
            cnt += part1_bfs(region, x, 1)
        res *= cnt

    return res


def build_robot_maps(
        region: list[str],
        goals: tuple[tuple[int, int], ...],
        robots: tuple[tuple[int, int], ...],
) -> tuple[list[list[int]], list[list[int]], tuple[int, ...]]:
    """per robot: exact maze distance to its goal plus a flat (cell * 4 + direction) transition table"""
    distances: list[list[int]] = []
    transitions: list[list[int]] = []
    starts: list[int] = []
    for (gx, gy), robot in zip(goals, robots):
        index: dict[tuple[int, int], int] = {(gx, gy): 0}
        cells = [(gx, gy)]
        dist = [0]
        todo = deque([(gx, gy)])
        while todo:
            x, y = todo.popleft()
            current = index[(x, y)]
            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nx, ny = x + dx, y + dy
                if region[ny][nx] != '#' and (nx, ny) not in index:
                    index[(nx, ny)] = len(cells)
                    cells.append((nx, ny))
                    dist.append(dist[current] + 1)
                    todo.append((nx, ny))
        table: list[int] = []
        for x, y in cells:
            current = index[(x, y)]
            table.extend((
                index.get((x, y - 1), current),
                index.get((x, y + 1), current),
                index.get((x - 1, y), current),
                index.get((x + 1, y), current),
            ))
        distances.append(dist)
        transitions.append(table)
        starts.append(index[robot])
    return distances, transitions, tuple(starts)


def calc_heuristic(
        state: tuple[int, ...],
        distances: list[list[int]],
) -> int:
    return max(distances[i][state[i]] for i in range(len(state)))


def part2_a_star(region: list[str]) -> int:
    goals = tuple((x, len(region) - 2) for x, c in enumerate(region[-2]) if c == 'S')
    robots: tuple[tuple[int, int], ...] = tuple(
        (x, 1) for x, c in enumerate(region[1]) if c == '@')
    distances: list[list[int]]
    transitions: list[list[int]]
    start: tuple[int, ...]
    distances, transitions, start = build_robot_maps(region, goals, robots)
    todo: list[tuple[int, int, tuple[int, ...]]] = [
        (calc_heuristic(start, distances), 0, start)
    ]
    best: dict[tuple[int, ...], int] = {start: 0}
    while todo:
        _, cnt, state = heappop(todo)
        if cnt != best[state]:
            continue
        if calc_heuristic(state, distances) == 0:
            return cnt
        for direction in range(4):
            next_cells: list[int] = []
            for i in range(len(state)):
                next_cells.append(transitions[i][state[i] * 4 + direction])
            new_state: tuple[int, ...] = tuple(next_cells)
            new_g = cnt + 1
            previous = best.get(new_state)
            if previous is None or new_g < previous:
                best[new_state] = new_g
                heappush(todo, (
                    new_g + calc_heuristic(new_state, distances),
                    new_g,
                    new_state,
                ))

    assert False


def part2(data: list[list[str]]) -> int:
    res = 1
    for region in data:
        res *= part2_a_star(region)
    return res


def main(test: bool) -> None:
    data = get_input(test)

    sum1 = part1(data)
    sum2 = part2(data)

    print('part1:', sum1)
    if sum1 not in [48384, 56958648320]:
        print('wrong answer part 1', file=sys.stderr)
        sys.exit(1)
    print('part2:', sum2)
    if sum2 not in [21 * 16 * 34, 1061886400]:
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
