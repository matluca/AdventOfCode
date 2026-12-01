#!/usr/bin/env python3

def get_input(filename):
    f = open(filename, 'r')
    lines = f.readlines()
    f.close()
    return [int(l.strip()) for l in lines]


def sol1(filename):
    ids = get_input(filename)
    id_count = {x: ids.count(x) for x in set(ids)}
    sorted_ids_count = sorted(id_count.items(), key=lambda item: - item[1])
    return sorted_ids_count[0][0] * sorted_ids_count[1][0] * sorted_ids_count[2][0]


def sol2(filename):
    ids = get_input(filename)
    id_count = {x: ids.count(x) for x in set(ids)}
    sorted_ids_count = sorted(id_count.items(), key=lambda item: item[1])
    return sorted_ids_count[0][0] * sorted_ids_count[1][0] * sorted_ids_count[2][0]


if __name__ == '__main__':
    print('--- Part 1 ---')
    print(f'Test: {sol1("test.txt")}')
    print(f'Solution: {sol1("input.txt")}')
    print('--- Part 2 ---')
    print(f'Test: {sol2("test.txt")}')
    print(f'Solution: {sol2("input.txt")}')
