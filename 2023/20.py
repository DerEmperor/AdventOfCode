#!/usr/bin/env python
import os
import sys
import time
from abc import abstractmethod, ABC
from collections import defaultdict, deque
from enum import Enum
from math import lcm

original_stdout = sys.stdout


class WrongAnswer(Exception):
    pass


class Pulse(Enum):
    HIGH = 1
    LOW = 0


class Module(ABC):
    def __init__(self, name: str, outputs: list[str]):
        self.name = name
        self.outputs = outputs

    @abstractmethod
    def process(self, pulse: Pulse, in_name: str) -> Pulse | None:
        ...


class FlipFlop(Module):
    def __init__(self, name: str, outputs: list[str]):
        super().__init__(name, outputs)
        self.is_on = False

    def process(self, pulse: Pulse, in_name: str) -> Pulse | None:
        if pulse == Pulse.HIGH:
            return None
        self.is_on = not self.is_on
        if self.is_on:
            return Pulse.HIGH
        else:
            return Pulse.LOW


class Conjunction(Module):
    """NAND module"""

    def __init__(self, name: str, outputs: list[str]):
        super().__init__(name, outputs)
        self.input_states: dict[str, Pulse] = {}

    def add_input(self, name: str):
        self.input_states[name] = Pulse.LOW

    def process(self, pulse: Pulse, in_name: str) -> Pulse:
        self.input_states[in_name] = pulse
        if all(p == Pulse.HIGH for p in self.input_states.values()):
            return Pulse.LOW
        else:
            return Pulse.HIGH


def get_input(test: bool) -> tuple[list[str], dict[str, Module]]:
    bc: list[str] | None = None
    modules: dict[str, Module] = {}
    filename = 'inputs_2023/20_test.txt' if test else 'inputs_2023/20.txt'
    with open(filename, 'r') as file:
        input_ = file.readlines()
        for line in input_:
            if line[0] == 'b':
                bc = line.strip().split('-> ')[1].split(', ')
                continue
            else:
                name, out = line[1:-1].split(' -> ')
                out = out.split(', ')
                if line[0] == '%':
                    module = FlipFlop(name, out)
                elif line[0] == '&':
                    module = Conjunction(name, out)
                else:
                    assert False
                modules[name] = module
    assert bc is not None

    # fill inputs of conjunctions
    for module in modules.values():
        for output_name in module.outputs:
            output_module = modules.get(output_name)
            if isinstance(output_module, Conjunction):
                output_module.add_input(module.name)
    for output_name in bc:
        output_module = modules.get(output_name)
        if isinstance(output_module, Conjunction):
            output_module.add_input('broadcaster')

    return bc, modules


def part1(bc: list[str], modules: dict[str, Module]) -> int:
    cnt = {Pulse.HIGH: 0, Pulse.LOW: 0}
    for _ in range(1000):
        todo: deque[tuple[str, Pulse, str]] = deque()
        # broadcast button press: the button's low pulse to the broadcaster counts too
        cnt[Pulse.LOW] += 1
        for name in bc:
            todo.append((name, Pulse.LOW, 'broadcaster'))

        # process pulses
        while todo:
            name, pulse, origin = todo.popleft()
            cnt[pulse] += 1
            module = modules.get(name)
            if module is None:
                continue  # untyped modules (output, rx, ...) are sinks
            new_pulse = module.process(pulse, origin)
            if new_pulse is not None:
                for output in module.outputs:
                    todo.append((output, new_pulse, name))
    return cnt[Pulse.HIGH] * cnt[Pulse.LOW]


def part2(bc: list[str], modules: dict[str, Module]) -> int:
    # rx gets a low pulse only when the conjunction feeding it remembers
    # "high" for all of its own inputs.  Each input sends a high pulse
    # periodically, so the first press at which all of them are high at the
    # same time is the least common multiple of their individual periods.
    feed = next((m for m in modules.values() if 'rx' in m.outputs), None)
    if feed is None:
        return 0  # this input has no rx module (e.g. the small example)
    watched = set(feed.input_states)
    first_high: dict[str, int] = {}
    for press_no in range(1, 10**6):
        todo: deque[tuple[str, Pulse, str]] = deque()
        for name in bc:
            todo.append((name, Pulse.LOW, 'broadcaster'))
        while todo:
            name, pulse, origin = todo.popleft()
            if name == feed.name and pulse == Pulse.HIGH:
                # `origin` is the input module that sent this high pulse
                first_high.setdefault(origin, press_no)
            module = modules.get(name)
            if module is None:
                continue
            new_pulse = module.process(pulse, origin)
            if new_pulse is not None:
                for output in module.outputs:
                    todo.append((output, new_pulse, name))
        if len(first_high) == len(watched):
            return lcm(*first_high.values())
    return -1


def main(test: bool):
    # each part needs a fresh module state: the simulation mutates it
    sum1 = part1(*get_input(test))
    sum2 = part2(*get_input(test))

    sys.stdout = original_stdout  # enable print
    print('part1:', sum1)
    if sum1 not in [11687500, 777666211]:
        raise WrongAnswer('part1')
    print('part2:', sum2)
    if sum2 not in [0, 243081086866483]:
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
