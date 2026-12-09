#!/usr/bin/env python3
from collections import deque

def get_input(filename):
    f = open(filename, 'r')
    lines = f.readlines()
    f.close()
    grid = {}
    for i, line in enumerate(lines):
        for j, c in enumerate(line.strip()):
            if c != '.':
                grid[(i, j)] = c
    return grid, len(lines), len(lines[0].strip())


def link_north(p, grid, size_x, size_y):
    q = p[0] - 1, p[1]
    if q[0] < 0 or q[0] >= size_x or q[1] < 0 or q[1] >= size_y:
        return False
    if q not in grid.keys():
        return True
    return grid[q] in ['|', 'F', '7']


def forced_north(p, grid, size_x, size_y):
    q = p[0] - 1, p[1]
    return q in grid.keys() and grid[q] in ['|', 'F', '7']


def link_south(p, grid, size_x, size_y):
    q = p[0] + 1, p[1]
    if q[0] < 0 or q[0] >= size_x or q[1] < 0 or q[1] >= size_y:
        return False
    if q not in grid.keys():
        return True
    return grid[q] in ['|', 'J', 'L']


def forced_south(p, grid, size_x, size_y):
    q = p[0] + 1, p[1]
    return q in grid.keys() and grid[q] in ['|', 'J', 'L']


def link_east(p, grid, size_x, size_y):
    q = p[0], p[1] + 1
    if q[0] < 0 or q[0] >= size_x or q[1] < 0 or q[1] >= size_y:
        return False
    if q not in grid.keys():
        return True
    return grid[q] in ['-', 'J', '7']


def forced_east(p, grid, size_x, size_y):
    q = p[0], p[1] + 1
    return q in grid.keys() and grid[q] in ['-', 'J', '7']


def link_west(p, grid, size_x, size_y):
    q = p[0], p[1] - 1
    if q[0] < 0 or q[0] >= size_x or q[1] < 0 or q[1] >= size_y:
        return False
    if q not in grid.keys():
        return True
    return grid[q] in ['-', 'L', 'F']


def forced_west(p, grid, size_x, size_y):
    q = p[0], p[1] - 1
    return q in grid.keys() and grid[q] in ['-', 'L', 'F']


def forced_value(p, grid, sx, sy):
    v = None
    if link_north(p, grid, sx, sy) and link_south(p, grid, sx, sy) and not link_east(p, grid, sx, sy) and not link_west(p, grid, sx, sy):
        v = '|'
    elif link_north(p, grid, sx, sy) and not link_south(p, grid, sx, sy) and link_east(p, grid, sx, sy) and not link_west(p, grid, sx, sy):
        v = 'L'
    elif link_north(p, grid, sx, sy) and not link_south(p, grid, sx, sy) and not link_east(p, grid, sx, sy) and link_west(p, grid, sx, sy):
        v = 'J'
    elif not link_north(p, grid, sx, sy) and link_south(p, grid, sx, sy) and link_east(p, grid, sx, sy) and not link_west(p, grid, sx, sy):
        v = 'F'
    elif not link_north(p, grid, sx, sy) and link_south(p, grid, sx, sy) and not link_east(p, grid, sx, sy) and link_west(p, grid, sx, sy):
        v = '7'
    elif not link_north(p, grid, sx, sy) and not link_south(p, grid, sx, sy) and link_east(p, grid, sx, sy) and link_west(p, grid, sx, sy):
        v = '-'
    elif forced_north(p, grid, sx, sy) and forced_south(p, grid, sx, sy):
        v = '|'
    elif forced_north(p, grid, sx, sy) and forced_east(p, grid, sx, sy):
        v = 'L'
    elif forced_north(p, grid, sx, sy) and forced_west(p, grid, sx, sy):
        v = 'J'
    elif forced_south(p, grid, sx, sy) and forced_east(p, grid, sx, sy):
        v = 'F'
    elif forced_south(p, grid, sx, sy) and forced_west(p, grid, sx, sy):
        v = '7'
    elif forced_east(p, grid, sx, sy) and forced_west(p, grid, sx, sy):
        v = '-'
    return v


def extend_grid(grid, sx, sy):
    while True:
        prev_len_grid = len(grid)
        for x in range(sx):
            for y in range(sy):
                p = (x, y)
                if p in grid.keys():
                    continue
                fv = forced_value(p, grid, sx, sy)
                if fv is not None:
                    grid[p] = fv
        if len(grid) == prev_len_grid:
            break
    return grid


def print_grid(grid, size_x, size_y):
    for x in range(size_x):
        for y in range(size_y):
            p = (x, y)
            c = '.'
            if p in grid.keys():
                c = grid[p]
            print(c, end='')
        print()


def base_time(c):
    if c == '|':
        return 2
    if c == '-':
        return 3
    if c == 'F':
        return 5
    if c == '7':
        return 7
    if c == 'L':
        return 11
    if c == 'J':
        return 13
    if c == '#':
        return 0
    return -100000000000000000


def score(grid):
    tot = 0
    for p, c in grid.items():
        tot += base_time(c) * (1 + p[0] + 1000 * p[1])
    return tot


def sol1(filename):
    grid, size_x, size_y = get_input(filename)
    grid = extend_grid(grid, size_x, size_y)
    return score(grid)


def extend_right(chain, grid, sx, sy):
    c, p = chain[-1], chain[-2]
    x, y = c
    if (x - 1, y) in grid.keys() and (x - 1, y) != p and link_north(c, grid, sx, sy):
        chain.append((x - 1, y))
        return chain, True
    if (x + 1, y) in grid.keys() and (x + 1, y) != p and link_south(c, grid, sx, sy):
        chain.append((x + 1, y))
        return chain, True
    if (x, y - 1) in grid.keys() and (x, y - 1) != p and link_west(c, grid, sx, sy):
        chain.append((x, y - 1))
        return chain, True
    if (x, y + 1) in grid.keys() and (x, y + 1) != p and link_east(c, grid, sx, sy):
        chain.append((x, y + 1))
        return chain, True
    return chain, False


def extend_left(chain, grid, sx, sy):
    c, p = chain[0], chain[1]
    x, y = c
    if (x - 1, y) in grid.keys() and (x - 1, y) != p and link_north(c, grid, sx, sy):
        chain.appendleft((x - 1, y))
        return chain, True
    if (x + 1, y) in grid.keys() and (x + 1, y) != p and link_south(c, grid, sx, sy):
        chain.appendleft((x + 1, y))
        return chain, True
    if (x, y - 1) in grid.keys() and (x, y - 1) != p and link_west(c, grid, sx, sy):
        chain.appendleft((x, y - 1))
        return chain, True
    if (x, y + 1) in grid.keys() and (x, y + 1) != p and link_east(c, grid, sx, sy):
        chain.appendleft((x, y + 1))
        return chain, True
    return chain, False


def find_chains(grid, sx, sy):
    chains = []
    for p in grid.keys():
        if grid[p] == '#':
            continue
        is_in_some_chain = False
        for chain in chains:
            if p in chain:
                is_in_some_chain = True
        if is_in_some_chain:
            continue
        chain = deque([p])
        x, y = p
        if (x - 1, y) in grid.keys() and link_north(p, grid, sx, sy):
            chain.append((x - 1, y))
        elif (x + 1, y) in grid.keys() and link_south(p, grid, sx, sy):
            chain.append((x + 1, y))
        elif (x, y - 1) in grid.keys() and link_west(p, grid, sx, sy):
            chain.append((x, y - 1))
        elif (x, y + 1) in grid.keys() and link_east(p, grid, sx, sy):
            chain.append((x, y + 1))
        if len(chain) == 1:
            chains.append(chain)
            continue
        while True:
            chain, er = extend_right(chain, grid, sx, sy)
            chain, el = extend_left(chain, grid, sx, sy)
            if not er and not el:
                break
        chains.append(chain)
    return chains


def check_loops(grid, sx, sy):
    chains = find_chains(grid, sx, sy)
    for chain in chains:
        if len(chain) < 2:
            continue
        next_points = []
        for end in [(chain[0], chain[1]), (chain[-1], chain[-2])]:
            c, p = end
            n = None
            if p[0] == c[0] - 1:
                if grid[c] == '|':
                    n = (c[0] + 1, c[1])
                elif grid[c] == 'L':
                    n = (c[0], c[1] + 1)
                elif grid[c] == 'J':
                    n = (c[0], c[1] - 1)
            elif p[0] == c[0] + 1:
                if grid[c] == '|':
                    n = (c[0] - 1, c[1])
                elif grid[c] == 'F':
                    n = (c[0], c[1] + 1)
                elif grid[c] == '7':
                    n = (c[0], c[1] - 1)
            elif p[1] == c[1] - 1:
                if grid[c] == '-':
                    n = (c[0], c[1] + 1)
                elif grid[c] == '7':
                    n = (c[0] + 1, c[1])
                elif grid[c] == 'J':
                    n = (c[0] - 1, c[1])
            if p[1] == c[1] + 1:
                if grid[c] == '-':
                    n = (c[0], c[1] - 1)
                elif grid[c] == 'F':
                    n = (c[0] + 1, c[1])
                elif grid[c] == 'L':
                    n = (c[0] - 1, c[1])
            next_points.append(n)
        a, b = next_points
        if abs(a[0] - b[0]) + abs(a[1] - b[1]) != 1:
            continue
        grid[a] = '#'
        fv = forced_value(b, grid, sx, sy)
        if fv is not None:
            grid[b] = fv
        del grid[a]
        if b not in grid.keys():
            grid[b] = '#'
        fv = forced_value(a, grid, sx, sy)
        if fv is not None:
            grid[a] = fv
        if grid[b] == '#':
            del grid[b]
    return grid

def sol2(filename):
    grid, size_x, size_y = get_input(filename)
    while len(grid) < size_x * size_y:
        grid = extend_grid(grid, size_x, size_y)
        if len(grid) == size_x * size_y:
            break
        grid = check_loops(grid, size_x, size_y)
    return score(grid)


if __name__ == '__main__':
    print('--- Part 1 ---')
    print(f'Test: {sol1("test.txt")}')
    print(f'Test: {sol1("test2.txt")}')
    print(f'Solution: {sol1("input.txt")}')
    print('--- Part 2 ---')
    print(f'Test: {sol2("test.txt")}')
    print(f'Test: {sol2("test2.txt")}')
    print(f'Solution: {sol2("input.txt")}')
