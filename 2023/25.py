#!/usr/bin/env python
import os
import sys
import time
from collections import deque

original_stdout = sys.stdout


class WrongAnswer(Exception):
    pass


def get_input(test: bool) -> dict[str, list[str]]:
    graph: dict[str, list[str]] = {}
    filename = 'inputs_2023/25_test.txt' if test else 'inputs_2023/25.txt'
    with open(filename, 'r') as file:
        input_ = file.readlines()
    for line in input_:
        node, neighbours = line.strip().split(': ')
        for neighbour in neighbours.split(' '):
            # the wires are undirected: register both directions
            graph.setdefault(node, [])
            graph.setdefault(neighbour, [])
            graph[node].append(neighbour)
            graph[neighbour].append(node)
    # drop duplicates, in case a wire is listed from both of its ends
    for node in graph:
        graph[node] = list(dict.fromkeys(graph[node]))
    return graph


def max_flow(
        graph: dict[str, list[str]],
        source: str,
        sink: str,
        limit: int,
) -> tuple[int, dict[tuple[str, str], int]]:
    """Edmonds-Karp on unit capacities, stopping after `limit` units."""
    capacity: dict[tuple[str, str], int] = {}
    for node, neighbours in graph.items():
        for neighbour in neighbours:
            capacity[(node, neighbour)] = 1
            capacity[(neighbour, node)] = 1

    flow = 0
    while flow < limit:
        # breadth-first search for an augmenting path
        parent: dict[str, str | None] = {source: None}
        queue = deque([source])
        while queue and sink not in parent:
            node = queue.popleft()
            for neighbour in graph[node]:
                if neighbour not in parent and capacity[(node, neighbour)] > 0:
                    parent[neighbour] = node
                    queue.append(neighbour)
        if sink not in parent:
            break
        # every capacity is 1, so one unit of flow uses the whole path
        node = sink
        while parent[node] is not None:
            prev = parent[node]
            capacity[(prev, node)] -= 1
            capacity[(node, prev)] += 1
            node = prev
        flow += 1
    return flow, capacity


def find_cut(graph: dict[str, list[str]]) -> tuple[set[str], set[str]]:
    """Cut the minimum number of wires; return the two groups it separates.

    The puzzle guarantees three wires are enough, so run max-flow between a
    fixed source and each candidate sink: a sink on the other side of the cut
    gives flow == 3 (a sink on the same side needs more).  The source group
    is then everything still reachable in the residual graph."""
    nodes = list(graph)
    source = nodes[0]
    for sink in nodes[1:]:
        flow, capacity = max_flow(graph, source, sink, 4)
        if flow != 3:
            continue
        left = {source}
        queue = deque([source])
        while queue:
            node = queue.popleft()
            for neighbour in graph[node]:
                if neighbour not in left and capacity[(node, neighbour)] > 0:
                    left.add(neighbour)
                    queue.append(neighbour)
        return left, set(nodes) - left
    assert False


def part1(graph: dict[str, list[str]]) -> int:
    left, right = find_cut(graph)
    return len(left) * len(right)


def main(test: bool):
    graph = get_input(test)

    sum1 = part1(graph)

    sys.stdout = original_stdout  # enable print
    print('part1:', sum1)
    if sum1 not in [54, 619225]:
        raise WrongAnswer('part1')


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
