from aoc import Solution

class Solution(Solution):
    def __init__(self):
        super().__init__(2021, 1)
        #TODO: parse data
        self.data = [int(x) for x in self.data]

    def part1(self):
        count = 0
        for i in range(1, len(self.data)):
            if self.data[i] > self.data[i-1]:
                count += 1
        return count

    def part2(self):
        prev_sum = 9999999999999999999999999

        count = 0

        for i in range(len(self.data)-3+1):
            suma = sum(self.data[i:i+3])
            if suma > prev_sum:
                count += 1
            prev_sum = suma

        return count