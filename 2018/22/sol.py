#!/usr/bin/env python3
import heapq
from functools import lru_cache

def get_input(filename):
    f = open(filename, 'r')
    lines = f.readlines()
    f.close()
    depth = int(lines[0].strip().split(': ')[1])
    target = tuple([int(x) for x in lines[1].strip().split(': ')[1].split(',')])
    return depth, target


@lru_cache(maxsize=None)
def geological_index(p, depth, target):
    if p in [(0, 0), target]:
        return 0
    x, y = p
    if y == 0:
        return x * 16807
    if x == 0:
        return y * 48271
    return erosion_level((x - 1, y), depth, target) * erosion_level((x, y - 1), depth, target)


@lru_cache(maxsize=None)
def erosion_level(p, depth, target):
    return (geological_index(p, depth, target) + depth) % 20183


def compute_risk(depth, target):
    risk = {(0, 0): 0, target: 0}
    tx, ty = target
    for x in range(0, tx + 50):
        for y in range(0, ty + 50):
            if (x, y) in [(0, 0), target]:
                risk[(x, y)] = 0
            else:
                risk[(x, y)] = erosion_level((x, y), depth, target) % 3
    return risk


def sol1(filename):
    depth, target = get_input(filename)
    risk = compute_risk(depth, target)
    tot = 0
    for x in range(0, target[0] + 1):
        for y in range(0, target[1] + 1):
            tot += risk[(x, y)]
    return tot


def to_key(pos, tools):
    return tuple([pos[0], pos[1], tools[0], tools[1]])


def neighbours(pos, tools, depth, target, risk):
    x, y = pos
    climbing_gear, torch = tools
    n = []
    for p in [(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)]:
        if p[0] < 0 or p[1] < 0 or p[0] >= target[0] + 50 or p[1] >= target[1] + 50 :
            continue
        e = risk[p]
        if (e == 0 and tools != (0, 0)) or (e == 1 and torch == 0) or (e == 2 and climbing_gear == 0):
            n.append((1, p, tools))
    possible_tools = [(0, 0), (1, 0), (0, 1)]
    for pt in possible_tools:
        if pt != tools:
            e = erosion_level(pos, depth, target) % 3
            if (e == 0 and pt != (0, 0)) or (e == 1 and pt[1] == 0) or (e == 2 and pt[0] == 0):
                n.append((7, pos, pt))
    return n


def sol2(filename):
    depth, target = get_input(filename)
    risk = compute_risk(depth, target)
    seen = set(to_key((0, 0), (0, 1)))
    queue = [(0, to_key((0, 0), (0, 1)))]
    while queue:
        current_distance, current_key = heapq.heappop(queue)
        if current_key in seen:
            continue
        current_pos = (current_key[0], current_key[1])
        current_tools = (current_key[2], current_key[3])
        seen.add(current_key)
        if current_pos == target and current_tools[1] == 1:
            return current_distance
        for n in neighbours(current_pos, current_tools, depth, target, risk):
            extra_dist, new_pos, new_tools = n
            if new_pos[0] > target[0] + 50 or new_pos[1] > target[1] + 50:
                continue
            new_key = to_key(new_pos, new_tools)
            if new_key in seen:
                continue
            heapq.heappush(queue, (current_distance + extra_dist, new_key))
    return None


if __name__ == '__main__':
    print('--- Part 1 ---')
    print(f'Test: {sol1("test.txt")}')
    print(f'Solution: {sol1("input.txt")}')
    print('--- Part 2 ---')
    print(f'Test: {sol2("test.txt")}')
    print(f'Solution: {sol2("input.txt")}')
