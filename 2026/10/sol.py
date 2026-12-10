#!/usr/bin/env python3
from collections import deque
import heapq

def get_input(filename):
    f = open(filename, 'r')
    raw = f.read()
    f.close()
    regions_raw = raw.split('\n\n')
    regions = []
    for region_raw in regions_raw:
        region = {}
        lines = region_raw.split('\n')
        for i, line in enumerate(lines):
            for j, c in enumerate(line):
                if c != '.':
                    region[(i, j)] = c
        regions.append(region)
    return regions


def neighbours(p, region):
    n = []
    x, y = p
    for q in [(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)]:
        if q not in region.keys() or region[q] != '#':
            n.append(q)
    return n


def distance_from_shelter(p, region):
    visited = set()
    queue = deque([(int(0), p)])
    while queue:
        current_len, current = queue.popleft()
        visited.add(current)
        if current in region.keys() and region[current] == 'S':
            return current_len
        for n in neighbours(current, region):
            if n not in visited:
                queue.append((current_len + 1, n))
    return -1000000000000000


def sol1(filename):
    regions = get_input(filename)
    res = 1
    for region in regions:
        robots = [p for p, v in region.items() if v == '@']
        steps = [distance_from_shelter(robot, region) for robot in robots]
        res *= sum(steps)
    return res


def neighbours2(robots, region):
    n = []
    for d in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
        new_robots = []
        for robot in robots:
            new_robot = (robot[0] + d[0], robot[1] + d[1])
            if new_robot not in region.keys() or region[new_robot] != '#':
                new_robots.append(new_robot)
            else:
                new_robots.append(robot)
        if new_robots != robots:
            n.append(tuple(new_robots))
    return n


def heuristics(robots, region, dist):
    return sum([dist[robot] for robot in robots])


def sol2(filename):
    regions = get_input(filename)
    steps = []
    for region in regions:
        size_x = int(max([p[0] for p in region.keys()]))
        size_y = int(max([p[1] for p in region.keys()]))
        dist = {}
        for x in range(1, size_x):
            for y in range(1, size_y):
                if (x, y) not in region.keys() or region[(x, y)] != '#':
                    dist[(x, y)] = distance_from_shelter((x, y), region)
        robots = tuple([p for p, v in region.items() if v == '@'])
        shelters = tuple([p for p, v in region.items() if v == 'S'])
        queue = [(heuristics(robots, region, dist), 0, robots)]
        heapq.heapify(queue)
        best = {robots: 0}
        while queue:
            h, d, current_robots = heapq.heappop(queue)
            if current_robots in best.keys() and d > best[current_robots]:
                    continue
            if current_robots == shelters:
                steps.append(d)
                break
            for n in neighbours2(current_robots, region):
                new_h = d + 1 + heuristics(n, region, dist)
                if (n in best.keys() and d + 1 < best[n]) or n not in best.keys():
                    best[n] = d + 1
                    heapq.heappush(queue, (new_h, d + 1, n))
    res = 1
    for s in steps:
        res *= s
    return res


if __name__ == '__main__':
    print('--- Part 1 ---')
    print(f'Test: {sol1("test.txt")}')
    print(f'Solution: {sol1("input.txt")}')
    print('--- Part 2 ---')
    print(f'Test: {sol2("test.txt")}')
    print(f'Solution: {sol2("input.txt")}')
