#!/usr/bin/env python3

def get_input(filename):
    f = open(filename, 'r')
    lines = f.readlines()
    f.close()
    return [l.strip() for l in lines]


pattern = ['r', 'o', 'y', 'g', 'b', 'v']


def distance(p, q):
    d = pattern.index(q) - pattern.index(p)
    if d <= 0:
        d += 6
    return d


def sol1(filename):
    programs = get_input(filename)
    sol = []
    for program in programs:
        steps = 0
        current = 'r'
        for c in program:
            steps += distance(c, current)
            current = c
        sol.append(steps)
    return sol


def sol2(filename):
    programs = get_input(filename)
    sol = []
    for program in programs:
        steps = 0
        current = 'r'
        while len(program) > 0:
            for i in range(6):
                next_ch = pattern[(pattern.index(current) - i) % 6]
                if next_ch in program:
                    steps += 6 - i + 6 * (program.count(next_ch) - 1)
                    program = [ch for ch in program if ch != next_ch]
                    current = next_ch
                    break
        sol.append(steps)
    return sol


if __name__ == '__main__':
    print('--- Part 1 ---')
    print(f'Test: {sol1("test.txt")}')
    print(f'Solution: {sol1("input.txt")}')
    print('--- Part 2 ---')
    print(f'Test: {sol2("test2.txt")}')
    print(f'Solution: {sol2("input.txt")}')
