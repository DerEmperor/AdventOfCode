#!/usr/bin/env python
import os
import sys
import time

original_stdout = sys.stdout


class WrongAnswer(Exception):
    pass


def get_input(test: bool) -> list[str]:
    data = []
    filename = 'inputs_2023/23_test.txt' if test else 'inputs_2023/23.txt'
    with open(filename, 'r') as file:
        input_ = file.readlines()
        for line in input_:
            data.append(line[:-1])
    return data


DIRECTIONS = {
    'v': (0, 1),
    '^': (0, -1),
    '<': (-1, 0),
    '>': (1, 0),
}

def part1(data: list[str]) -> int:
    # the start is the only path tile in the top row, the goal in the bottom row
    start = (data[0].index('.'), 0)
    goal = (data[-1].index('.'), len(data) - 1)
    visited = {start}

    def neighbours(x: int, y: int) -> list[tuple[int, int]]:
        # statically legal targets: inside the map, not forest, slopes downhill
        res = []
        for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            nx, ny = x + dx, y + dy
            if not (0 <= nx < len(data[0]) and 0 <= ny < len(data)):
                continue
            tile = data[ny][nx]
            if tile == '#':
                continue
            if tile in DIRECTIONS and (dx, dy) != DIRECTIONS[tile]:
                continue  # slopes may only be entered downhill
            res.append((nx, ny))
        return res

    # explicit stack instead of recursion (the real path is thousands of tiles
    # long); `visited` holds the tiles on the current path
    best = 0
    stack = [(start[0], start[1], 0, neighbours(start[0], start[1]))]
    while stack:
        x, y, steps, todo = stack[-1]
        if not todo:
            stack.pop()
            visited.discard((x, y))
            continue
        nx, ny = todo.pop()
        if (nx, ny) in visited:  # the path rule is checked right before use
            continue
        if (nx, ny) == goal:
            best = max(best, steps + 1)
            continue
        visited.add((nx, ny))
        stack.append((nx, ny, steps + 1, neighbours(nx, ny)))
    return best


def part2(data: list[str]) -> int:
    start = (data[0].index('.'), 0)
    goal = (data[-1].index('.'), len(data) - 1)

    def neighbours(x: int, y: int) -> list[tuple[int, int]]:
        # in part 2 the slopes are normal path tiles
        res = []
        for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            nx, ny = x + dx, y + dy
            if (0 <= nx < len(data[0]) and 0 <= ny < len(data)
                    and data[ny][nx] != '#'):
                res.append((nx, ny))
        return res

    # compress the maze: a node is the start, the goal or any tile where you
    # have a choice (more than two exits); everything in between is a corridor
    # with exactly one way forward, so its length can be an edge weight
    nodes = {start, goal}
    for y in range(len(data)):
        for x in range(len(data[0])):
            if data[y][x] != '#' and len(neighbours(x, y)) != 2:
                nodes.add((x, y))

    graph: dict[tuple[int, int], dict[tuple[int, int], int]] = {n: {} for n in nodes}
    for node in nodes:
        for first in neighbours(*node):
            prev, cur, length = node, first, 1
            while cur not in nodes:
                prev, cur = cur, [n for n in neighbours(*cur) if n != prev][0]
                length += 1
            # keep the longest corridor in case two of them connect the same nodes
            if length > graph[node].get(cur, 0):
                graph[node][cur] = length
            if length > graph[cur].get(node, 0):
                graph[cur][node] = length

    # now the same "enumerate every simple path, keep the max" DFS as part 1,
    # but only over the few junction nodes
    best = 0
    visited = {start}

    def dfs(node: tuple[int, int], total: int) -> None:
        nonlocal best
        if node == goal:
            best = max(best, total)
            return
        for nxt, length in graph[node].items():
            if nxt not in visited:
                visited.add(nxt)
                dfs(nxt, total + length)
                visited.remove(nxt)

    dfs(start, 0)
    return best


def main(test: bool):
    data = get_input(test)

    sum1 = part1(data)
    sum2 = part2(data)

    sys.stdout = original_stdout  # enable print
    print('part1:', sum1)
    if sum1 not in [94, 2042]:
        raise WrongAnswer('part1')
    print('part2:', sum2)
    if sum2 not in [154, 6466]:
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
