from aoc import Solution

class Solution(Solution):
    def __init__(self):
        super().__init__(2021, 7)
        self.data = [int(x) for x in self.data[0].strip().split(",")]
        # self.data = [16,1,2,0,4,2,7,1,2,14]

    def part1(self):
        min_fuel = 99999999999

        for pos in range(max(self.data)):
            fuel = 0
            for val in self.data:
                fuel += abs(val - pos)
            if fuel < min_fuel:
                min_fuel = fuel

        return min_fuel

    def part2(self):
        min_fuel = 99999999999

        for pos in range(max(self.data)):
            fuel = 0
            for val in self.data:
                n = abs(val-pos)
                fuel += n * (n+1) // 2
            if fuel < min_fuel:
                min_fuel = fuel

        return min_fuel