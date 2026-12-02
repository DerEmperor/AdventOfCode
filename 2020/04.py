#!/usr/bin/env python
import os
import sys
import time

original_stdout = sys.stdout


class WrongAnswer(Exception):
    pass


def get_input(test: bool) -> list[dict[str, str]]:
    data = [{}]
    filename = 'inputs_2020/04_test.txt' if test else 'inputs_2020/04.txt'
    with open(filename, 'r') as file:
        input_ = file.readlines()
        for line in input_:
            if line == '\n':
                data.append({})
                continue
            for kv in line[:-1].split(' '):
                k, v = kv.split(':')
                data[-1][k] = v

    return data


def part1(passports: list[dict[str, str]]) -> int:
    res = 0
    for passport in passports:
        valid = True
        for req_key in ['byr', 'iyr', 'eyr', 'hgt', 'hcl', 'ecl', 'pid']:
            if req_key not in passport:
                valid = False
                break
        if valid:
            res += 1
    return res


def is_valid(passport: dict[str, str]) -> bool:
    # byr
    try:
        byr = passport.get('byr', '0')
        if not (len(byr) == 4 and 1920 <= int(byr) <= 2002):
            return False

        iyr = passport.get('iyr', '0')
        if not (len(iyr) == 4 and 2010 <= int(iyr) <= 2020):
            return False

        eyr = passport.get('eyr', '0')
        if not (len(eyr) == 4 and 2020 <= int(eyr) <= 2030):
            return False

        hgt = passport.get('hgt', '0mm')
        if len(hgt) < 3:
            return False
        unit = hgt[-2:]
        val = int(hgt[:-2])
        if unit == 'cm':
            if not 150 <= val <= 193:
                return False
        elif unit == 'in':
            if not 59 <= val <= 76:
                return False
        else:
            return False

        hcl = passport.get('hcl', '0')
        if not (len(hcl) == 7 and hcl[0] == '#' and all(c in '0123456789abcdef' for c in hcl[1:])):
            return False

        ecl = passport.get('ecl', '0')
        if ecl not in ['amb', 'blu', 'brn', 'gry', 'grn', 'hzl', 'oth']:
            return False

        pid = passport.get('pid', '0')
        if not (len(pid) == 9 and pid.isdigit()):
            return False
    except ValueError:
        return False
    return True


def part2(passports: list[dict[str, str]]) -> int:
    res = 0
    for passport in passports:
        if is_valid(passport):
            res += 1
    return res


def main(test: bool):
    data = get_input(test)

    sum1 = part1(data)
    sum2 = part2(data)

    sys.stdout = original_stdout  # enable print
    print('part1:', sum1)
    if sum1 not in [2, 200]:
        raise WrongAnswer('part1')
    print('part2:', sum2)
    if sum2 not in [2, 116]:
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
