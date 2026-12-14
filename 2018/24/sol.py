#!/usr/bin/env python3

class Group:
    def __init__(self, index, units, hit_points, attack_damage, attack_type, initiative, weaknesses, immunities):
        self.index = index
        self.units = units
        self.hit_points = hit_points
        self.attack_damage = attack_damage
        self.attack_type = attack_type
        self.initiative = initiative
        self.weaknesses = weaknesses
        self.immunities = immunities
        self.effective_power = self.units * self.attack_damage
        self.attacker = None
        self.target = None

    def compute_damage(self, enemy_group):
        damage = self.units * self.attack_damage
        if self.attack_type in enemy_group.immunities:
            return 0
        if self.attack_type in enemy_group.weaknesses:
            return damage * 2
        return damage


class Army:
    def __init__(self, groups):
        self.groups = groups
        self.enemy = None

    def set_enemy(self, enemy):
        self.enemy = enemy

    def target_selection(self):
        self.groups.sort(key=lambda x: (x.units * x.attack_damage, x.initiative), reverse=True)
        for group in self.groups:
            damages = {}
            for i, enemy_group in enumerate(self.enemy.groups):
                if enemy_group.attacker is not None:
                    continue
                damages[i] = group.compute_damage(enemy_group)
            if len(damages) == 0 or max(damages.values()) == 0:
                group.target = None
                continue
            idxs = [i for i, d in damages.items() if d == max(damages.values())]
            target_groups = [self.enemy.groups[i] for i in idxs]
            target_groups.sort(key=lambda x: (x.units * x.attack_damage, x.initiative), reverse=True)
            group.target = target_groups[0]
            target_groups[0].attacker = group


class Game:
    def __init__(self, armies):
        self.armies = armies
        self.armies[0].set_enemy(armies[1])
        self.armies[1].set_enemy(armies[0])

    def target_selection(self):
        self.armies[0].target_selection()
        self.armies[1].target_selection()

    def attack_phase(self):
        groups = self.armies[0].groups + self.armies[1].groups
        groups.sort(key=lambda x: x.initiative, reverse=True)
        for group in groups:
            if group.target is None:
                continue
            damage = group.compute_damage(group.target)
            group.target.units = max(0, group.target.units - damage // group.target.hit_points)

    def reset(self):
        self.armies[0].groups = [g for g in self.armies[0].groups if g.units > 0]
        self.armies[1].groups = [g for g in self.armies[1].groups if g.units > 0]
        for group in self.armies[0].groups + self.armies[1].groups:
            group.target = None
            group.attacker = None

    def is_over(self):
        return len(self.armies[0].groups) == 0 or len(self.armies[1].groups) == 0

    def winning_team_units(self):
        idx = 1 if len(self.armies[0].groups) == 0 else 0
        return idx, sum([g.units for g in self.armies[idx].groups])

    def print_status(self):
        for i, army in enumerate(self.armies):
            print("Army ", i)
            for group in army.groups:
                print(group.index, group.units)
        print()


def get_input(filename):
    f = open(filename, 'r')
    raw = f.read()
    f.close()
    armies = []
    for army_row in raw.strip().split("\n\n"):
        groups = []
        groups_raw = army_row.split("\n")
        for i, group_raw in enumerate(groups_raw[1:]):
            units = int(group_raw.split()[0])
            hit_points = int(group_raw.split()[4])
            attack_damage = int(group_raw.split("attack that does ")[1].split()[0])
            attack_type = group_raw.split("attack that does ")[1].split()[1]
            initiative = int(group_raw.split()[-1])
            weaknesses, immunities = [], []
            if "weak to" in group_raw:
                weaknesses = group_raw.split("weak to ")[1].split(")")[0].split(";")[0].split(", ")
            if "immune to" in group_raw:
                immunities = group_raw.split("immune to ")[1].split(")")[0].split(";")[0].split(", ")
            groups.append(Group(i + 1, units, hit_points, attack_damage, attack_type, initiative, weaknesses, immunities))
        armies.append(Army(groups))
    return Game(armies)


def game_result(filename, boost):
    game = get_input(filename)
    for group in game.armies[0].groups:
        group.attack_damage += boost
    while not game.is_over():
        units_before = sum(g.units for army in game.armies for g in army.groups)
        game.target_selection()
        game.attack_phase()
        game.reset()
        if units_before == sum(g.units for army in game.armies for g in army.groups):
            return 1, 0
    return game.winning_team_units()

def sol1(filename):
    i, wtu = game_result(filename, 0)
    return wtu


def sol2(filename):
    res = {0: game_result(filename, 0), 10000: game_result(filename, 10000)}
    a, b = 0, 10000
    while True:
        if b - a == 1:
            return res[b][1]
        c = (a + b) // 2
        res[c] = game_result(filename, c)
        if res[c][0] == 1:
            a = c
        else:
            b = c


if __name__ == '__main__':
    print('--- Part 1 ---')
    print(f'Test: {sol1("test.txt")}')
    print(f'Solution: {sol1("input.txt")}')
    print('--- Part 2 ---')
    print(f'Test: {sol2("test.txt")}')
    print(f'Solution: {sol2("input.txt")}')
