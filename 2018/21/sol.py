#!/usr/bin/env python3

def get_input(filename):
    f = open(filename, 'r')
    lines = f.readlines()
    f.close()
    instr_pointer = int(lines[0].strip().split()[1])
    instructions = []
    for line in lines[1:]:
        instr = line.split()[0]
        values = [int(x) for x in line.strip().split()[1:]]
        a, b, c = values
        instructions.append((instr, a, b, c))
    return instr_pointer, instructions


def apply(instr, registers, a, b, c):
    if instr == 'addr':
        registers[c] = registers[a] + registers[b]
    elif instr == 'addi':
        registers[c] = registers[a] + b
    elif instr == 'mulr':
        registers[c] = registers[a] * registers[b]
    elif instr == 'muli':
        registers[c] = registers[a] * b
    elif instr == 'banr':
        registers[c] = registers[a] & registers[b]
    elif instr == 'bani':
        registers[c] = registers[a] & b
    elif instr == 'borr':
        registers[c] = registers[a] | registers[b]
    elif instr == 'bori':
        registers[c] = registers[a] | b
    elif instr == 'setr':
        registers[c] = registers[a]
    elif instr == 'seti':
        registers[c] = a
    elif instr == 'gtir':
        registers[c] = 1 if a > registers[b] else 0
    elif instr == 'gtri':
        registers[c] = 1 if registers[a] > b else 0
    elif instr == 'gtrr':
        registers[c] = 1 if registers[a] > registers[b] else 0
    elif instr == 'eqir':
        registers[c] = 1 if a == registers[b] else 0
    elif instr == 'eqri':
        registers[c] = 1 if registers[a] == b else 0
    elif instr == 'eqrr':
        registers[c] = 1 if registers[a] == registers[b] else 0

# function extracted from my concrete program, no general solution
def with_flag(n):
    if (n // pow(2, 16)) % 2 == 1:
        return n
    return n + pow(2, 16)


def base_256_digits(n):
    digits = []
    while n > 0:
        digits.append(n % 256)
        n //= 256
    return digits


def next_r5(previous):
    value = 13284195
    for digit in base_256_digits(with_flag(previous)):
        value = ((value + digit) * 65899) % pow(2, 24)
    return value


def sol1(filename):
    instr_pointer, instructions = get_input(filename)
    registers = [0] * 6
    l = 0
    while 0 <= registers[instr_pointer] < len(instructions):
        instr, a, b, c = instructions[registers[instr_pointer]]
        apply(instr, registers, a, b, c)
        l += 1
        if registers[instr_pointer] == 28:
            return registers[5]
        registers[instr_pointer] += 1
        if l > 3000000:
            break
    return 0


def sol2(filename):
    r5 = 0
    seen = set()
    while True:
        nextr5 = next_r5(r5)
        if nextr5 in seen:
            break
        seen.add(nextr5)
        r5 = nextr5
    return r5


if __name__ == '__main__':
    print('--- Part 1 ---')
    print(f'Solution: {sol1("input.txt")}')
    print('--- Part 2 ---')
    print(f'Solution: {sol2("input.txt")}')
