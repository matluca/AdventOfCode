#!/usr/bin/env python3

def get_input(filename):
    f = open(filename, 'r')
    lines = f.readlines()
    f.close()
    robots = []
    for line in lines:
        pos = tuple([int(x) for x in line.split('<')[1].split('>')[0].split(',')])
        radius = int(line.strip().split('r=')[1])
        robots.append((pos, radius))
    return robots


def distance(r1, r2):
    a, b, c = r1[0]
    x, y, z = r2[0]
    return abs(a - x) + abs (b - y) + abs(c - z)


def in_range(r1, r2):
    return distance(r1, r2) <= r1[1]


def sol1(filename):
    robots = get_input(filename)
    max_radius = max([r[1] for r in robots])
    strongest = [r for r in robots if r[1] == max_radius][0]
    return sum([1 for r2 in robots if in_range(strongest, r2)])


def find_clique(robots):
    reachables = []
    for r1 in robots:
        reachable = 0
        for r2 in robots:
            if distance(r1, r2) <= r1[1] + r2[1]:
                reachable += 1
        reachables.append(reachable)
    possible_size = 0
    for i, r in enumerate(sorted(reachables)):
        if len(reachables) - i <= r:
            possible_size = r
            break
    possible_clique = []
    for i, r in enumerate(reachables):
        if r >= possible_size:
            possible_clique.append(robots[i])
    is_clique = True
    for r1 in possible_clique:
        for r2 in possible_clique:
            if distance(r1, r2) > r1[1] + r2[1]:
                is_clique = False
                break
    if is_clique and possible_size == len(possible_clique):
        return possible_clique
    return None


def find_intersection(clique):
    min_a = max([rob[0][0] + rob[0][1] + rob[0][2] - rob[1] for rob in clique])
    max_a = min([rob[0][0] + rob[0][1] + rob[0][2] + rob[1] for rob in clique])
    min_b = max([rob[0][0] + rob[0][1] - rob[0][2] - rob[1] for rob in clique])
    max_b = min([rob[0][0] + rob[0][1] - rob[0][2] + rob[1] for rob in clique])
    min_c = max([rob[0][0] - rob[0][1] + rob[0][2] - rob[1] for rob in clique])
    max_c = min([rob[0][0] - rob[0][1] + rob[0][2] + rob[1] for rob in clique])
    min_d = max([-rob[0][0] + rob[0][1] + rob[0][2] - rob[1] for rob in clique])
    max_d = min([-rob[0][0] + rob[0][1] + rob[0][2] + rob[1] for rob in clique])
    return min_a, max_a, min_b, max_b, min_c, max_c, min_d, max_d


def sol2(filename):
    robots = get_input(filename)
    clique = find_clique(robots)
    if clique is None:
        return None
    min_a, max_a, min_b, max_b, min_c, max_c, min_d, max_d = find_intersection(clique)
    shortest = 100000000000000
    for a in range(min_a, max_a + 1):
        for b in range(min_b, max_b + 1):
            for c in range(min_c, max_c + 1):
                for d in range(min_d, max_d + 1):
                    if (a + b + c - d) % 4 > 0 or (a + b - c + d) % 4 > 0 or (a - b) % 2 > 0 or (a - b) != (c + d):
                        continue
                    x, y, z = (a + b + c - d) // 4, (a + b - c + d) // 4, (a - b) // 2
                    dist = abs(x) + abs(y) + abs(z)
                    if dist < shortest:
                        shortest = dist
    return shortest


if __name__ == '__main__':
    print('--- Part 1 ---')
    print(f'Test: {sol1("test.txt")}')
    print(f'Solution: {sol1("input.txt")}')
    print('--- Part 2 ---')
    print(f'Test: {sol2("test2.txt")}')
    print(f'Solution: {sol2("input.txt")}')
