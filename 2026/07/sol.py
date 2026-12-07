#!/usr/bin/env python3
import numpy as np


def get_input(filename):
    f = open(filename, 'r')
    lines = f.readlines()
    f.close()
    instr = []
    keys = set()
    for line in lines:
        k = line.split()[0]
        keys.add(k)
        if 'is at' in line:
            typ = '@'
            coord = tuple([int(x) for x in line.strip().split()[3].split(',')])
            instr.append((k, typ, coord))
        elif 'from' in line:
            typ = 'diff'
            coord = tuple([int(x) for x in line.strip().split()[2].split(',')])
            instr.append((k, typ, coord, line.strip().split()[4]))
            keys.add(line.strip().split()[4])
        elif 'is between' in line:
            typ = 'mean'
            instr.append((k, typ, line.strip().split()[3], line.strip().split()[5]))
            keys.add(line.strip().split()[3])
            keys.add(line.strip().split()[5])
    return instr, sorted(keys)


def sol1(filename):
    instr, _ = get_input(filename)
    coords = {}
    while 'SHOVEL' not in coords.keys():
        for i in instr:
            key = i[0]
            value = i[1:]
            if value[0] == '@':
                coords[key] = value[1]
            elif value[0] == 'diff' and value[2] in coords.keys():
                coords[key] = (coords[value[2]][0] + value[1][0], coords[value[2]][1] + value[1][1])
            elif value[0] == 'mean' and value[1] in coords.keys() and value[2] in coords.keys():
                p = coords[value[1]]
                q = coords[value[2]]
                coords[key] = ((p[0] + q[0]) // 2, (p[1] + q[1]) // 2)
    return coords['SHOVEL']


def sol2(filename):
    instr, keys = get_input(filename)
    idx = {k: i for i, k in enumerate(keys)}
    rows, bx, by = [], [], []
    for inst in instr:
        k, v = inst[0], inst[1:]
        typ = v[0]
        row = [0] * len(keys)
        row[idx[k]] = 1
        if typ == '@':
            row[idx[k]] = 1
            bx.append(v[1][0])
            by.append(v[1][1])
        elif typ == 'diff':
            row[idx[v[2]]] = -1
            bx.append(v[1][0])
            by.append(v[1][1])
        elif typ == 'mean':
            p, q = v[1], v[2]
            row[idx[p]] = -0.5
            row[idx[q]] = -0.5
            bx.append(0)
            by.append(0)
        rows.append(row)
    A = np.array(rows)
    bx = np.array(bx)
    by = np.array(by)
    solx = np.linalg.lstsq(A, bx)[0]
    soly = np.linalg.lstsq(A, by)[0]
    return round(solx[idx['X']]), round(soly[idx['X']])


if __name__ == '__main__':
    print('--- Part 1 ---')
    print(f'Test: {sol1("test.txt")}')
    print(f'Solution: {sol1("input.txt")}')
    print('--- Part 2 ---')
    print(f'Solution: {sol2("input.txt")}')
