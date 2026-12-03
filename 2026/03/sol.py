#!/usr/bin/env python3

def get_input(filename):
    f = open(filename, 'r')
    lines = f.readlines()
    f.close()
    trees = set()
    for i, line in enumerate(lines):
        for j, c in enumerate(line.strip()):
            if c == '#':
                trees.add((i, j))
    return trees


def sol1(filename):
    trees = get_input(filename)
    squares = 0
    for a in trees:
        for b in trees:
            x1, y1 = a
            x2, y2 = b
            if x2 - x1 == y2 - y1 > 0 and (x1, y2) in trees and (x2, y1) in trees:
                squares += 1
    return squares


def sol2(filename):
    trees = get_input(filename)
    squares = 0
    trees_list = list(trees)
    for i, a in enumerate(trees_list):
        remaining_trees = set(trees_list[i + 1:])
        for b in remaining_trees:
            x1, y1 = a
            x2, y2 = b
            if (x1 + x2 + y2 - y1) % 2 != 0 or (y1 + y2 + x1 - x2) % 2 != 0:
                continue
            c = ((x1 + x2 + y2 - y1) // 2, (y1 + y2 + x1 - x2) // 2)
            d = ((x1 + x2 + y1 - y2) // 2, (y1 + y2 + x2 - x1) // 2)
            if c in remaining_trees and d in remaining_trees:
                squares += 1
    return squares


if __name__ == '__main__':
    print('--- Part 1 ---')
    print(f'Test: {sol1("test.txt")}')
    print(f'Solution: {sol1("input.txt")}')
    print('--- Part 2 ---')
    print(f'Test: {sol2("test2.txt")}')
    print(f'Solution: {sol2("input.txt")}')
