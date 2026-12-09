#!/usr/bin/env python
import sys
import time
from collections import deque


# ┌ ┐ └ ┘ | - # .


def get_input(test: bool) -> list[list[str]]:
    data: list[list[str]] = []
    filename = 'inputs_2026/09_test2.txt' if test else 'inputs_2026/09.txt'
    with open(filename, 'r') as file:
        input_ = ''.join(file.readlines())[:-1]
        input_ = input_.replace('F', '┌').replace('7', '┐').replace('J', '┘').replace('L', '└')
        for line in input_.split('\n'):
            data.append(list(line))
    return data


def fill_in(data: list[list[str]]) -> list[list[str]]:
    n = len(data[0])
    m = len(data)
    changed = True
    while changed:
        changed = False
        for y, line in enumerate(data[1:-1], 1):
            for x, c in enumerate(line[1:-1], 1):
                if c != '.':
                    continue
                # check each wire possibility
                # first check if 2 wires can be connected
                # second check if there are 2 walls
                # check -
                if data[y][x - 1] in '-┌└' and data[y][x + 1] in '-┘┐':
                    data[y][x] = '-'
                    changed = True
                    continue
                elif data[y - 1][x] in '-└┘#' and data[y + 1][x] in '-┌┐#':
                    data[y][x] = '-'
                    changed = True
                    continue
                # check |
                if data[y - 1][x] in '|┌┐' and data[y + 1][x] in '|└┘':
                    data[y][x] = '|'
                    changed = True
                    continue
                elif data[y][x - 1] in '|┘┐#' and data[y][x + 1] in '|┌└#':
                    data[y][x] = '|'
                    changed = True
                    continue
                # check └
                if data[y - 1][x] in '|┌┐' and data[y][x + 1] in '-┘┐':
                    data[y][x] = '└'
                    changed = True
                    continue
                elif data[y + 1][x] in '-┌┐#' and data[y][x - 1] in '|┘┐#':
                    data[y][x] = '└'
                    changed = True
                    continue
                # check ┘
                if data[y - 1][x] in '|┌┐' and data[y][x - 1] in '-┌└':
                    data[y][x] = '┘'
                    changed = True
                    continue
                elif data[y + 1][x] in '-┌┐#' and data[y][x + 1] in '|┌└#':
                    data[y][x] = '┘'
                    changed = True
                    continue
                # check ┐
                if data[y + 1][x] in '|└┘' and data[y][x - 1] in '-┌└':
                    data[y][x] = '┐'
                    changed = True
                    continue
                elif data[y - 1][x] in '-└┘#' and data[y][x + 1] in '|┌└#':
                    data[y][x] = '┐'
                    changed = True
                    continue
                # check ┌
                if data[y + 1][x] in '|└┘' and data[y][x + 1] in '-┘┐':
                    data[y][x] = '┌'
                    changed = True
                    continue
                elif data[y - 1][x] in '-└┘#' and data[y][x - 1] in '|┘┐#':
                    data[y][x] = '┌'
                    changed = True
                    continue

    return data


TIME_TRACE = {
    '|': 2,
    '-': 3,
    '┌': 5,
    '└': 11,
    '┐': 7,
    '┘': 13,
    '#': 0,
    '.': 0,
}


def calc_print_time(data: list[list[str]]) -> int:
    res = 0
    for y, line in enumerate(data[1:-1]):
        for x, c in enumerate(line[1:-1]):
            res += TIME_TRACE[c] * (1 + y + x * 1000)

    return res


def part1(data: list[list[str]]) -> int:
    n = len(data)

    # pad data: outside the board nothing can connect, so pad with obstructions
    for row in data:
        row.insert(0, '#')
        row.append('#')
    data.insert(0, ['#'] * (n + 2))
    data.append(['#'] * (n + 2))

    data = fill_in(data)
    return calc_print_time(data)

DIRS = ((-1, 0), (0, 1), (1, 0), (0, -1))
OPP = (2, 3, 0, 1)
SHAPE_MASK = {
    '|': (1 << 0) | (1 << 2),
    '-': (1 << 1) | (1 << 3),
    '┌': (1 << 2) | (1 << 1),
    '┐': (1 << 2) | (1 << 3),
    '└': (1 << 0) | (1 << 1),
    '┘': (1 << 0) | (1 << 3),
}
MASK_CHAR = {mask: c for c, mask in SHAPE_MASK.items()}


class RollbackDSU:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.size = [1] * n
        self.history: list[tuple[int, int, int, int, int]] = []

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            x = self.parent[x]
        return x

    def union(self, a: int, b: int) -> bool:
        root_a, root_b = self.find(a), self.find(b)
        if root_a == root_b:
            return False
        if self.size[root_a] < self.size[root_b]:
            root_a, root_b = root_b, root_a
        self.history.append(
            (root_b, self.parent[root_b], root_a, self.size[root_a], self.size[root_b])
        )
        self.parent[root_b] = root_a
        self.size[root_a] += self.size[root_b]
        return True

    def snapshot(self) -> int:
        return len(self.history)

    def rollback(self, snapshot: int) -> None:
        while len(self.history) > snapshot:
            root_b, old_parent, root_a, old_size_a, old_size_b = self.history.pop()
            self.parent[root_b] = old_parent
            self.size[root_a] = old_size_a
            self.size[root_b] = old_size_b


class LoopSolver:
    """complete a padded part-1 board so every trace forms a single closed loop"""

    def __init__(self, board: list[list[str]]):
        self.board = board
        height, width = len(board), len(board[0])
        self.cells: list[tuple[int, int]] = []
        self.cell_id: dict[tuple[int, int], int] = {}
        for y in range(1, height - 1):
            for x in range(1, width - 1):
                if board[y][x] != '#':
                    self.cell_id[(y, x)] = len(self.cells)
                    self.cells.append((y, x))

        n = self.n = len(self.cells)
        self.possible = [0] * n
        self.neighbour = [[-1] * 4 for _ in range(n)]
        for i, (y, x) in enumerate(self.cells):
            mask = 0
            for d, (dy, dx) in enumerate(DIRS):
                j = self.cell_id.get((y + dy, x + dx), -1)
                self.neighbour[i][d] = j
                if j >= 0:
                    mask |= 1 << d
            self.possible[i] = mask

        self.on = [0] * n
        self.off = [0] * n
        for i, (y, x) in enumerate(self.cells):
            c = board[y][x]
            if c != '.':
                mask = SHAPE_MASK[c] & self.possible[i]
                self.on[i] = mask
                self.off[i] = self.possible[i] & ~mask

        self.dsu = RollbackDSU(n)
        self.trail: list[tuple[int, int, int]] = []
        self.nodes = 0

        # push the known shapes onto both ends of every edge
        for i in range(n):
            for d in range(4):
                if self.neighbour[i][d] < 0:
                    continue
                if (self.on[i] >> d) & 1:
                    assert self.set_edge(i, d, 1)
                elif (self.off[i] >> d) & 1:
                    assert self.set_edge(i, d, 0)
        # make the DSU reflect every edge that is already ON
        for i in range(n):
            for d in range(4):
                j = self.neighbour[i][d]
                if j >= 0 and ((self.on[i] >> d) & 1):
                    self.dsu.union(i, j)

    def unknown(self, i: int) -> int:
        return self.possible[i] & ~self.on[i] & ~self.off[i]

    def set_edge(self, i: int, d: int, value: int) -> bool:
        j = self.neighbour[i][d]
        bit = 1 << d
        jbit = 1 << OPP[d]
        if value:
            if (self.off[i] & bit) or (self.off[j] & jbit):
                return False
            was_on = bool(self.on[i] & bit) and bool(self.on[j] & jbit)
            if not (self.on[i] & bit):
                self.on[i] |= bit
                self.trail.append((0, i, bit))
            if not (self.on[j] & jbit):
                self.on[j] |= jbit
                self.trail.append((0, j, jbit))
            if not was_on and not self.dsu.union(i, j):
                # this would close a cycle; only allowed once every cell is in it
                root = self.dsu.find(i)
                if self.dsu.size[root] != self.n:
                    return False
            return True
        if (self.on[i] & bit) or (self.on[j] & jbit):
            return False
        if not (self.off[i] & bit):
            self.off[i] |= bit
            self.trail.append((1, i, bit))
        if not (self.off[j] & jbit):
            self.off[j] |= jbit
            self.trail.append((1, j, jbit))
        return True

    def rollback(self, dsu_snapshot: int, trail_snapshot: int) -> None:
        self.dsu.rollback(dsu_snapshot)
        while len(self.trail) > trail_snapshot:
            kind, i, bit = self.trail.pop()
            if kind == 0:
                self.on[i] &= ~bit
            else:
                self.off[i] &= ~bit

    def propagate(self, start) -> bool:
        queue = deque(start)
        queued = set(start)
        while queue:
            i = queue.popleft()
            queued.discard(i)
            on = self.on[i].bit_count()
            unknown = self.unknown(i).bit_count()
            if on > 2 or on + unknown < 2:
                return False
            if on == 2:
                bits = self.unknown(i)
                while bits:
                    bit = bits & -bits
                    bits ^= bit
                    d = bit.bit_length() - 1
                    if not self.set_edge(i, d, 0):
                        return False
                    j = self.neighbour[i][d]
                    if j >= 0 and j not in queued:
                        queued.add(j)
                        queue.append(j)
            elif on + unknown == 2:
                bits = self.unknown(i)
                while bits:
                    bit = bits & -bits
                    bits ^= bit
                    d = bit.bit_length() - 1
                    if not self.set_edge(i, d, 1):
                        return False
                    j = self.neighbour[i][d]
                    if j >= 0 and j not in queued:
                        queued.add(j)
                        queue.append(j)
        return True

    def solve(self) -> bool:
        if not self.propagate(range(self.n)):
            return False
        return self.search()

    def search(self) -> bool:
        self.nodes += 1
        if all(mask.bit_count() == 2 for mask in self.on):
            return self.dsu.size[self.dsu.find(0)] == self.n

        best, best_unknown = -1, 99
        for i in range(self.n):
            if self.on[i].bit_count() < 2:
                unknown = self.unknown(i).bit_count()
                if 0 < unknown < best_unknown:
                    best, best_unknown = i, unknown
        if best < 0:
            return False

        bits = self.unknown(best)
        d = (bits & -bits).bit_length() - 1
        for value in (1, 0):
            dsu_snapshot = self.dsu.snapshot()
            trail_snapshot = len(self.trail)
            if self.set_edge(best, d, value) \
                    and self.propagate([best, self.neighbour[best][d]]) \
                    and self.search():
                return True
            self.rollback(dsu_snapshot, trail_snapshot)
        return False

    def final_board(self) -> list[list[str]]:
        result = [row[:] for row in self.board]
        for i, (y, x) in enumerate(self.cells):
            result[y][x] = MASK_CHAR[self.on[i]]
        return result


def part2(data: list[list[str]]) -> int:
    sys.setrecursionlimit(100_000)
    solver = LoopSolver(data)
    assert solver.solve()
    return calc_print_time(solver.final_board())

def main(test: bool):
    data = get_input(test)

    sum1 = part1(data)
    sum2 = part2(data)

    print('part1:', sum1)
    if sum1 not in [50104, 290521, 1853455, 8117765593]:
        print('wrong answer part 1', file=sys.stderr)
        sys.exit(1)
    print('part2:', sum2)
    if sum2 not in [50104, 662985, 2663193, 8827908951]:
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
