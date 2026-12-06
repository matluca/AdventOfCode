#!/usr/bin/env python3
import math


def get_input(filename):
    f = open(filename, 'r')
    lines = f.readlines()
    f.close()
    graph = {}
    for line in lines:
        a = line.split('-')[0]
        links = line.strip().split('-')[1].split(',')
        if a not in graph.keys():
            graph[a] = []
        graph[a] += links
        for link in links:
            if link not in graph.keys():
                graph[link] = []
            graph[link].append(a)
    return graph


def remove_border(graph):
    border = [k for k in graph.keys() if len(graph[k]) in [2, 3]]
    return {k: [x for x in v if x not in border] for k, v in graph.items() if k not in border}


def sol1(filename):
    graph = get_input(filename)
    while len(graph) > 1:
        graph = remove_border(graph)
    return list(graph.keys())[0]


def build_coordinates(graph, corner, direction):
    size = int(math.sqrt(len(graph)))
    border = {k: v for k, v in graph.items() if len(v) in [2, 3]}
    coords ={}
    current = [k for k, v in border.items() if len(v) == 2][corner]
    coords[(0, 0)] = current
    current = [k for k, v in border.items() if current in v and k not in coords.values()][direction]
    coords[(1, 0)] = current
    for i in range(2, size):
        next_p = [k for k, v in border.items() if current in v and k not in coords.values()][0]
        coords[(i, 0)] = next_p
        current = next_p
    for i in range(1, size):
        next_p = [k for k, v in border.items() if current in v and k not in coords.values()][0]
        coords[(size - 1, i)] = next_p
        current = next_p
    for i in range(1, size):
        next_p = [k for k, v in border.items() if current in v and k not in coords.values()][0]
        coords[(size - i - 1, size - 1)] = next_p
        current = next_p
    for i in range(1, size - 1):
        next_p = [k for k, v in border.items() if current in v and k not in coords.values()][0]
        coords[(0, size - i - 1)] = next_p
        current = next_p
    for i in range(1, size - 1):
        for j in range(1, size - 1):
            p = [k for k, v in graph.items() if coords[(i - 1, j)] in v and coords[(i, j - 1)] in v and k not in coords.values()][0]
            coords[(i, j)] = p
    return coords


def sol2(filename, desired, light):
    graph = get_input(filename)
    for corner in range(4):
        for direction in range(2):
            coords = build_coordinates(graph, corner, direction)
            diffs = []
            for i in range(1, 4):
                coord = [k for k, v in coords.items() if v == str(i)][0]
                des = (desired[i * 2 - 2], desired[i * 2 - 1])
                diffs.append((des[0] - coord[0], des[1] - coord[1]))
            if diffs[0] == diffs[1] == diffs[2]:
                coord = [k for k, v in coords.items() if v == str(light)][0]
                return coord[0] + diffs[0][0], coord[1] + diffs[0][1]
    return None


if __name__ == '__main__':
    print('--- Part 1 ---')
    print(f'Test: {sol1("test.txt")}')
    print(f'Solution: {sol1("input.txt")}')
    print('--- Part 2 ---')
    print(f'Test: {sol2("test.txt", (11, 20, 10, 22, 12, 20), 7)}')
    print(f'Solution: {sol2("input.txt", (47, 30, 29, 59, 56, 35), 2026)}')
