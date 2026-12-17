#!/usr/bin/env python3

def get_input(filename):
    f = open(filename, 'r')
    lines = f.readlines()
    f.close()
    return [tuple([int(x) for x in line.strip().split(',')]) for line in lines]


def dist(s1, s2):
    return sum([abs(s1[i] - s2[i]) for i in range(4)])


def sol1(filename):
    stars = get_input(filename)
    constellations = []
    for star in stars:
        matches = set()
        for i, constellation in enumerate(constellations):
            for star2 in constellation:
                if dist(star, star2) <= 3:
                    matches.add(i)
                    continue
        if len(matches) == 0:
            constellations.append({star})
        else:
            c0 = constellations[min(matches)]
            c0.add(star)
            to_remove = []
            for i in matches:
                if i == min(matches):
                    continue
                c0 |= constellations[i]
                to_remove.append(constellations[i])
            for cr in to_remove:
                constellations.remove(cr)
    return len(constellations)


if __name__ == '__main__':
    print('--- Part 1 ---')
    print(f'Test: {sol1("test.txt")}')
    print(f'Solution: {sol1("input.txt")}')
