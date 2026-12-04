#!/usr/bin/env python3

def get_input(filename):
    f = open(filename, 'r')
    lines = f.readlines()
    f.close()
    return [line.strip() for line in lines]


def matches(substr, code):
    sub = list(substr)
    for i, c1 in enumerate(code):
        if c1 != '?' and sub[i % len(sub)] == '?':
            sub[i % len(sub)] = c1
        if c1 != '?' and c1 != sub[i % len(sub)]:
            return False
    return True


def min_length(code):
    for l in range(1, len(code) + 1):
        if matches(code[:l], code):
            return l
    return -1000000000


def sol1(filename):
    codes = get_input(filename)
    return sum([min_length(code) for code in codes])


def sol2(filename):
    codes = get_input(filename)
    return min_length(''.join(codes))


if __name__ == '__main__':
    print('--- Part 1 ---')
    print(f'Test: {sol1("test.txt")}')
    print(f'Solution: {sol1("input.txt")}')
    print('--- Part 2 ---')
    print(f'Test: {sol2("test2.txt")}')
    print(f'Solution: {sol2("input.txt")}')
