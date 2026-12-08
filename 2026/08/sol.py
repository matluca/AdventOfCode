#!/usr/bin/env python3
import math

def get_input(filename):
    f = open(filename, 'r')
    lines = f.readlines()
    f.close()
    seed = lines[0].strip().split(': ')[1]
    start = int(lines[1].strip().split(': ')[1])
    length = int(lines[2].strip().split(': ')[1])
    return seed, start, length


def sol1(filename):
    seed, start, length = get_input(filename)
    pwd = seed
    n = 1
    while len(pwd) < start + length:
        add = pwd[n-1:2*n-1]
        pwd = pwd + add[::-1]
        n += 1
    return pwd[start-1:start+length-1]


def largest_triangular_below(n):
    return (math.isqrt(8 * n - 7) + 1) // 2


def sol2(filename):
    seed, start, length = get_input(filename)
    pwd = ''
    for i in range(start + 100000000000000, start + 100000000000000 + length):
        x = i
        while x > len(seed):
            n_steps = largest_triangular_below(x - len(seed))
            new_x = n_steps + n_steps - (x - len(seed) - n_steps * (n_steps - 1) // 2)
            x = new_x
        pwd += seed[x - 1]
    return pwd


if __name__ == '__main__':
    print('--- Part 1 ---')
    print(f'Test: {sol1("test.txt")}')
    print(f'Solution: {sol1("input.txt")}')
    print('--- Part 2 ---')
    print(f'Test: {sol2("test.txt")}')
    print(f'Solution: {sol2("input.txt")}')
