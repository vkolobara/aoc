from common.solution import Solution

class Day(Solution):
    def __init__(self, cookie):
        super().__init__(2019, 1, cookie)

    def level1(self, inp):
        total_fuel = 0
        for x in inp:
            mass = int(x)
            fuel = mass // 3 - 2
            total_fuel += fuel
        return str(total_fuel)

    def level2(self, inp):
        total_fuel = 0
        for x in inp:
            mass = int(x)
            total_fuel += calculate_fuel(mass)
        return str(total_fuel)

def calculate_fuel(mass):
    if mass <= 0:
        return 0
    fuel = max(mass // 3 - 2, 0)
    return fuel + calculate_fuel(fuel)