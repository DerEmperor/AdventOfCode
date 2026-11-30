#!/usr/bin/env python
import os
import sys
import time

from z3 import Int, Solver, sat

original_stdout = sys.stdout


class WrongAnswer(Exception):
    pass


t_coords = tuple[int, int, int]
t_hail = tuple[t_coords, t_coords]


def get_input(test: bool) -> list[t_hail]:
    data = []
    filename = 'inputs_2023/24_test.txt' if test else 'inputs_2023/24.txt'
    with open(filename, 'r') as file:
        input_ = file.readlines()
        for line in input_:
            pos, vel = line[:-1].split(' @ ')
            pos = tuple(int(x) for x in pos.split(', '))
            vel = tuple(int(x) for x in vel.split(', '))
            data.append((pos, vel))
    return data


def paths_cross(hail1: t_hail, hail2: t_hail, lo: int, hi: int) -> bool:
    """Do the two 2D paths cross inside [lo, hi]^2, in the future for both?
    Everything is exact integer arithmetic: floats are not precise enough at
    this scale, and a float is never a member of an integer range."""
    (px1, py1, _), (vx1, vy1, _) = hail1
    (px2, py2, _), (vx2, vy2, _) = hail2
    dx = px2 - px1
    dy = py2 - py1
    det = vx1 * vy2 - vx2 * vy1
    if det == 0:
        return False  # parallel or even collinear: no single crossing point
    # crossing times: t1 = num1 / det, t2 = num2 / det
    num1 = vy2 * dx - vx2 * dy
    num2 = vy1 * dx - vx1 * dy
    if num1 * det <= 0 or num2 * det <= 0:
        return False  # the crossing lies in the past for at least one hail
    # crossing point: (ix / det, iy / det)
    ix = px1 * det + num1 * vx1
    iy = py1 * det + num1 * vy1
    # lo <= ix / det <= hi; the bounds flip when det is negative
    if det > 0:
        lower, upper = lo * det, hi * det
    else:
        lower, upper = hi * det, lo * det
    return lower <= ix <= upper and lower <= iy <= upper


def part1(data: list[t_hail], area: range) -> int:
    lo, hi = area.start, area.stop - 1
    res = 0
    for i, hail1 in enumerate(data):
        for hail2 in data[i + 1:]:
            if paths_cross(hail1, hail2, lo, hi):
                res += 1
    return res


def find_rock(data: list[t_hail]) -> tuple[t_coords, t_coords]:
    """Find a rock (position, velocity) that collides with every hailstone.
    The rock is at P + t*V, a hailstone at p + t*v, and they meet at some
    time t.  Five hailstones give 15 equations for the 11 unknowns, which
    pins down the unique rock quickly (z3 solves it exactly)."""
    px, py, pz, vx, vy, vz = (Int(name) for name in ('px', 'py', 'pz', 'vx', 'vy', 'vz'))
    solver = Solver()
    for index, ((hx, hy, hz), (hvx, hvy, hvz)) in enumerate(data[:5]):
        t = Int(f't{index}')
        solver.add(t >= 0)
        solver.add(px + t * vx == hx + t * hvx)
        solver.add(py + t * vy == hy + t * hvy)
        solver.add(pz + t * vz == hz + t * hvz)
    assert solver.check() == sat
    model = solver.model()
    return ((model[px].as_long(), model[py].as_long(), model[pz].as_long()),
            (model[vx].as_long(), model[vy].as_long(), model[vz].as_long()))


def part2(data: list[t_hail]) -> int:
    pos, _ = find_rock(data)
    return pos[0] + pos[1] + pos[2]


def main(test: bool):
    data = get_input(test)
    area = range(7, 27 + 1) if test else range(200000000000000, 400000000000000 + 1)
    sum1 = part1(data, area)
    sum2 = part2(data)

    sys.stdout = original_stdout  # enable print
    print('part1:', sum1)
    if sum1 not in [2, 15107]:
        raise WrongAnswer('part1')
    print('part2:', sum2)
    if sum2 not in [47, 856642398547748]:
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
