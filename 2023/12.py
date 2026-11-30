#!/usr/bin/env python
"""
Execution time:
sum: 0,3 s
"""
from __future__ import annotations

import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Dict, List, Tuple


def get_input(test: bool) -> List[Tuple[str, Tuple[int, ...]]]:
    data = []
    filename = f"inputs_2023/{Path(__file__).stem}{'_test' if test else ''}.txt"
    with open(filename, 'r') as file:
        input_ = file.readlines()
        for line in input_:
            springs, checksum = line[:-1].split(' ')
            checksum = tuple(int(x) for x in checksum.split(','))
            new_springs = springs.replace('..', '.')
            while new_springs != springs:
                springs = new_springs
                new_springs = springs.replace('..', '.')
            data.append((springs, checksum))
    return data


def helper(springs: str, checksum: Tuple[int, ...]) -> int:
    """
    Count the ways to replace each '?' with '#' or '.' so that the maximal
    runs of '#' match `checksum` exactly.

    Instead of trying every one of the 2^(number of '?') combinations, scan
    the row once from left to right and only remember, for each state, how
    many prefixes of the already scanned part lead there.  A state is
    (finished_groups, open_run):

        finished_groups - how many checksum groups are already complete
        open_run        - length of the '#' run currently being extended

    Two prefixes ending in the same state are interchangeable for the rest of
    the row, so they are counted together instead of being explored
    separately.  The '#' transition may not make the open run longer than the
    group it belongs to, and the '.' transition closes the run, which must
    then match that group's length exactly.  The number of states per
    character is bounded by (number of groups + 1) * (longest group + 1), so
    the whole row takes roughly linear instead of exponential time.
    """
    n_groups = len(checksum)
    ways: Dict[Tuple[int, int], int] = {(0, 0): 1}
    for c in springs:
        next_ways: Dict[Tuple[int, int], int] = {}
        for (j, run), count in ways.items():
            if c in '#?':
                # '#' extends the open group, but not past its target length
                if j < n_groups and run < checksum[j]:
                    key = (j, run + 1)
                    next_ways[key] = next_ways.get(key, 0) + count
            if c in '.?':
                # '.' closes the open group (which must then match exactly)
                # or continues the gap between two groups
                if run == 0:
                    key = (j, 0)
                    next_ways[key] = next_ways.get(key, 0) + count
                elif j < n_groups and run == checksum[j]:
                    key = (j + 1, 0)
                    next_ways[key] = next_ways.get(key, 0) + count
        ways = next_ways
    # valid end states: all groups are finished, or the last group is exactly
    # completed by the end of the row (no trailing '.' required)
    total = ways.get((n_groups, 0), 0)
    if n_groups > 0:
        total += ways.get((n_groups - 1, checksum[-1]), 0)
    return total


def helper_caller(args: Tuple[str, Tuple[int, ...]]) -> int:
    springs, checksum = args
    return helper(springs, checksum)


def helper_caller2(args: Tuple[str, Tuple[int, ...]]) -> int:
    springs, checksum = args
    springs = ((springs + '?') * 5)[:-1]
    checksum = checksum * 5
    return helper(springs, checksum)


def main(test: bool):
    data = get_input(test)
    for part, fun in [(1, helper_caller), (2, helper_caller2)]:
        total = 0
        i = 0
        with ProcessPoolExecutor() as executor:
            for possible_arrangements in executor.map(fun, data):
                total += possible_arrangements
                i += 1
                print('\rprogress:', i, '/', len(data), end='', flush=True)
        print('\rpart ', part, ':', total)


if __name__ == '__main__':
    startTime = time.time()

    print('Test')
    main(True)
    print('real')
    main(False)

    executionTime = (time.time() - startTime)
    if executionTime > 1:
        print('Execution time:', round(executionTime, 2), 's')
    else:
        print('Execution time:', round(executionTime * 1000, 2), 'ms')
