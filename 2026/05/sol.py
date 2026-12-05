#!/usr/bin/env python3

def get_input(filename):
    f = open(filename, 'r')
    raw = f.read().strip()
    f.close()
    return raw.split()


def apply(value, button):
    button = button[1:-1]
    new_value = value
    if button.isdigit():
        new_value =  10 * value + int(button)
    elif button[0] == '*':
        new_value =  value * int(button[1:])
    elif button[0] == '/':
        new_value = value // int(button[1:])
    elif button[1:3] == '->':
        new_value = int(str(value).replace(button[0], button[3]))
    elif button == 'oct':
        new_value = int(format(value, 'o'))
    elif button == 'bksp':
        new_value = value // 10
    if new_value > 9999:
        return value
    return new_value


def sol1(filename):
    buttons = get_input(filename)
    seen = {0}
    for _ in range(3):
        new_values = set()
        for value in seen:
            for button in buttons:
                new_values.add(apply(value, button))
        seen |= new_values
    return sum(seen)


def sol2(filename):
    buttons = get_input(filename)
    seen = {0}
    while True:
        new_values = set()
        for value in seen:
            for button in buttons:
                new_values.add(apply(value, button))
        if len(seen) == len(seen | new_values):
            break
        seen |= new_values
    return sum(seen)


if __name__ == '__main__':
    print('--- Part 1 ---')
    print(f'Test: {sol1("test.txt")}')
    print(f'Solution: {sol1("input.txt")}')
    print('--- Part 2 ---')
    print(f'Test: {sol2("test.txt")}')
    print(f'Solution: {sol2("input.txt")}')
