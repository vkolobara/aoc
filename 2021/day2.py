from aoc import Solution

class Solution(Solution):
    def __init__(self):
        super().__init__(2021, 2)
        self.data = [(sp.split(" ")[0], int(sp.split(" ")[1])) for sp in self.data]

    def part1(self):
        horizontal, depth = 0, 0
        for row in self.data:
            if row[0] == "forward":
                horizontal += row[1]
            elif row[0] == "up":
                depth -= row[1]
            elif row[0] == "down":
                depth += row[1]
        return depth * horizontal

    def part2(self):
        horizontal, depth, aim = 0, 0, 0
        for row in self.data:
            if row[0] == "forward":
                horizontal += row[1]
                depth += (aim * row[1])
            elif row[0] == "up":
                aim -= row[1]
            elif row[0] == "down":
                aim += row[1]
        return depth * horizontal

