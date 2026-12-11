#!/usr/bin/env python3

def get_input(filename):
    f = open(filename, 'r')
    lines = f.readlines()
    f.close()
    return [line.strip() for line in lines]


def sol1(filename):
    program = get_input(filename)
    acc = 2026
    for line in program:
        operation = line.split('= ')[1]
        if 'if' in line:
            operation = operation + ' else acc'
        acc = eval(operation)
    return acc


def simplify_intervals(intervals):
    intervals.sort()
    new_intervals =[intervals[0]]
    for interval in intervals[1:]:
        a, b = new_intervals[-1]
        c, d = interval
        if c > b + 1:
            new_intervals.append(interval)
        else:
            new_intervals[-1] = (a, d)
    return new_intervals


def sol2(filename):
    program = get_input(filename)
    intervals = [(2026, 2026)]
    for i, line in enumerate(program[::-1]):
        operation = line.split('= ')[1].split(' if')[0]
        x = int(operation.split()[-1]) if ' + ' in operation else int(operation.split()[0])
        condition = line.split('if ')[1] if 'if' in line else None
        new_acc_intervals = []
        for interval in intervals:
            a, b = interval
            if condition is None:
                if ' + ' in operation:
                    new_acc_intervals.append((a - x, b - x))
                elif ' - ' in operation:
                    new_acc_intervals.append((x - b, x - a))
            if condition is not None:
                y = int(condition.split()[-1])
                if ' + ' in operation:
                    if ' > ' in condition:
                        if b > x + y:
                            new_acc_intervals.append((max(a, x + y + 1) - x, b - x))
                        if a <= y:
                            new_acc_intervals.append((a, min(b, y)))
                    elif ' < ' in condition:
                        if a < x + y:
                            new_acc_intervals.append((a - x, min(b, x + y - 1) - x))
                        if b >= y:
                            new_acc_intervals.append((max(a, y), b))
                elif ' - ' in operation:
                    if ' > ' in condition:
                        if a < x - y:
                            new_acc_intervals.append((x - min(b, x - y - 1), x - a))
                        if a <= y:
                            new_acc_intervals.append((a, min(b, y)))
                    if ' < ' in condition:
                        if b > x - y:
                            new_acc_intervals.append((x - b, x - max(a, x - y + 1)))
                        if b >= y:
                            new_acc_intervals.append((max(a, y), b))
        intervals = new_acc_intervals
        intervals = simplify_intervals(intervals)
    return sum([i[1] - i[0] + 1 for i in intervals])


if __name__ == '__main__':
    print('--- Part 1 ---')
    print(f'Test: {sol1("test.txt")}')
    print(f'Solution: {sol1("input.txt")}')
    print('--- Part 2 ---')
    print(f'Test: {sol2("test.txt")}')
    print(f'Solution: {sol2("input.txt")}')
