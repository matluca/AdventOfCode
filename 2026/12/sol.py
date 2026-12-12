#!/usr/bin/env python3
import functools
from collections import deque

def simple_distance(grid, p, q):
    if grid[p] == '#' or grid[q] == '#':
        return None
    queue = deque([(0, p)])
    seen = {p}
    while queue:
        length, current = queue.popleft()
        seen.add(current)
        if current == q:
            return length
        x, y = current
        for n in [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]:
            if n in grid.keys() and grid[n] == '.' and n not in seen:
                queue.append((length + 1, n))
    return None


def entrance(size, direction):
    m = size // 2
    if direction == 'W':
        return m, 0
    if direction == 'E':
        return m, size
    if direction == 'N':
        return 0, m
    return size, m


def opposite(direction):
    dirs = ['W', 'N', 'E', 'S']
    idx = dirs.index(direction)
    return dirs[(idx + 2) % 4]


def apply_dir(p, d):
    x, y = p
    if d == 'W':
        return x, y - 1
    if d == 'N':
        return x - 1, y
    if d == 'E':
        return x, y + 1
    return x + 1, y


def get_room(rooms, name):
    for room in rooms:
        if room.name == name:
            return room
    return None


class Room:
    def __init__(self, name, mundane, recursive):
        self.name = name
        self.mundane = mundane
        self.recursive = recursive

    @functools.cache
    def steps(self, a, b, level, rooms):
        if a == b:
            return None
        size = int(max([p[0] for p in self.mundane.keys()]))
        start, end = entrance(size, a), entrance(size, b)
        if level == 0:
            return simple_distance(self.mundane, start, end)
        options = []
        for end_dir in ['W', 'N', 'E', 'S']:
            if end_dir == b:
                continue
            queue = [(0, start, a)]
            seen = {(start, a)}
            while queue:
                queue.sort()
                length, current, direction = queue.pop(0)
                seen.add((current, direction))
                room = get_room(rooms, self.recursive[current])
                if current == end:
                    remaining = room.steps(direction, b, level - 1, rooms)
                    if remaining is not None:
                        options.append(length + remaining)
                    break
                for new_direction in ['W', 'N', 'E', 'S']:
                    if direction == new_direction:
                        continue
                    new_pos = apply_dir(current, new_direction)
                    if new_pos[0] < 0 or new_pos[0] > size or new_pos[1] < 0 or new_pos[1] > size:
                        continue
                    distance = room.steps(direction, new_direction, level - 1, rooms)
                    if distance is None:
                        continue
                    new_length = length + distance + 1
                    if (new_pos, new_direction) not in seen:
                        queue.append((new_length, new_pos, opposite(new_direction)))
            if len(options) > 0:
                return min(options)
        return None


def get_input(filename):
    f = open(filename, 'r')
    rooms_raw = f.read().split("\n\n\n")
    f.close()
    rooms = []
    for room_raw in rooms_raw:
        header, recursive_raw, mundane_raw = room_raw.split("\n\n")
        name = header.split("\"")[1]
        recursive = {}
        for i, line in enumerate(recursive_raw.split("\n")):
            for j, c in enumerate(line):
                recursive[(i, j)] = c
        mundane = {}
        for i, line in enumerate(mundane_raw.split("\n")):
            for j, c in enumerate(line):
                mundane[(i, j)] = c
        rooms.append(Room(name, mundane, recursive))
    return rooms


def sol1(filename):
    rooms = get_input(filename)
    rooms_dir = {}
    for room in rooms:
        rooms_dir[room.name] = room
    return rooms_dir['T'].steps('E', 'W', 9, tuple(rooms))


if __name__ == '__main__':
    print('--- Part 1 ---')
    print(f'Test: {sol1("test.txt")}')
    print(f'Solution: {sol1("input.txt")}')