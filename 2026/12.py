#!/usr/bin/env python
import sys
import time
from collections import deque
from heapq import heappop, heappush

t_room = tuple[list[str], list[str]]
t_matrix = list[list[int]]

INF = 10 ** 18
DIRS = [(-1, 0), (0, 1), (1, 0), (0, -1)]


def get_input(test: bool) -> dict[str, t_room]:
    data: dict[str, t_room] = {}
    filename = 'inputs_2026/12_test.txt' if test else 'inputs_2026/12.txt'
    with open(filename, 'r') as file:
        for line in file:
            room = line[6]
            recursive = []
            next(file)
            for line_inner in file:
                if line_inner == '\n':
                    break
                recursive.append(line_inner.strip())
            mundane = []
            for line_inner in file:
                if line_inner == '\n':
                    break
                mundane.append(line_inner.strip())
            data[room] = (recursive, mundane)
            try:
                tmp = next(file)
            except StopIteration:
                break

    return data


def base_matrix(mundane: list[str]) -> t_matrix:
    """shortest paths between the four doors inside a mundane room"""
    height = len(mundane)
    width = len(mundane[0])
    doors: dict[int, tuple[int, int]] = {}
    for side in range(4):
        for y in range(height):
            for x in range(width):
                if mundane[y][x] != '.':
                    continue
                on_border = (
                    (side == 0 and y == 0)
                    or (side == 1 and x == width - 1)
                    or (side == 2 and y == height - 1)
                    or (side == 3 and x == 0)
                )
                if on_border:
                    doors[side] = (y, x)

    matrix: t_matrix = [[INF] * 4 for _ in range(4)]
    for a, (ay, ax) in doors.items():
        dist = [[-1] * width for _ in range(height)]
        dist[ay][ax] = 0
        queue = deque([(ay, ax)])
        while queue:
            y, x = queue.popleft()
            for dy, dx in DIRS:
                ny, nx = y + dy, x + dx
                if 0 <= ny < height and 0 <= nx < width \
                        and mundane[ny][nx] != '#' and dist[ny][nx] < 0:
                    dist[ny][nx] = dist[y][x] + 1
                    queue.append((ny, nx))
        for b, (by, bx) in doors.items():
            if dist[by][bx] >= 0:
                matrix[a][b] = dist[by][bx]
    return matrix


def next_matrix(recursive: list[str], previous: dict[str, t_matrix]) -> t_matrix:
    """shortest paths between the four sides inside a recursively expanded room"""
    size = len(recursive)
    node_id: dict[tuple[int, int, int], int] = {}
    for i in range(size):
        for j in range(size):
            for side in range(4):
                node_id[(i, j, side)] = len(node_id)

    graph: list[list[tuple[int, int]]] = [[] for _ in node_id]
    for i in range(size):
        for j in range(size):
            child = previous[recursive[i][j]]
            for a in range(4):
                for b in range(4):
                    if child[a][b] < INF:
                        graph[node_id[(i, j, a)]].append((node_id[(i, j, b)], child[a][b]))
    for i in range(size):
        for j in range(size - 1):
            right = node_id[(i, j, 1)]
            left = node_id[(i, j + 1, 3)]
            graph[right].append((left, 1))
            graph[left].append((right, 1))
    for i in range(size - 1):
        for j in range(size):
            down = node_id[(i, j, 2)]
            up = node_id[(i + 1, j, 0)]
            graph[down].append((up, 1))
            graph[up].append((down, 1))

    boundary: dict[int, list[tuple[int, int, int]]] = {
        0: [(0, j, 0) for j in range(size)],
        1: [(i, size - 1, 1) for i in range(size)],
        2: [(size - 1, j, 2) for j in range(size)],
        3: [(i, 0, 3) for i in range(size)],
    }
    matrix: t_matrix = [[INF] * 4 for _ in range(4)]
    for a in range(4):
        best = [INF] * len(node_id)
        heap: list[tuple[int, int]] = []
        for position in boundary[a]:
            node = node_id[position]
            best[node] = 0
            heappush(heap, (0, node))
        while heap:
            dist, node = heappop(heap)
            if dist != best[node]:
                continue
            for neighbour, cost in graph[node]:
                new_dist = dist + cost
                if new_dist < best[neighbour]:
                    best[neighbour] = new_dist
                    heappush(heap, (new_dist, neighbour))
        for b in range(4):
            matrix[a][b] = min(best[node_id[position]] for position in boundary[b])
    return matrix


def solve(rooms: dict[str, t_room]) -> int:
    matrices = {
        name: base_matrix(mundane)
        for name, (recursive, mundane) in rooms.items()
    }
    # level 0 is the mundane room; level 9 means 8 recursive expansions
    for _ in range(9):
        matrices = {
            name: next_matrix(recursive, matrices)
            for name, (recursive, mundane) in rooms.items()
        }
    return matrices['T'][3][1]


def main(test: bool):
    data = get_input(test)

    sum1 = solve(data)

    print('part1:', sum1)
    if sum1 not in [19472200, ]:
        print('wrong answer part 1', file=sys.stderr)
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
