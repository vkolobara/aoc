from aoc import Solution

class Solution(Solution):
    def __init__(self):
        super().__init__(2021, 6)
        self.data = [int(x) for x in self.data[0].strip().split(",")]

    def part1(self, iters=80):
        data_l = self.data.copy()

        data = {0:0, 1:0, 2:0, 3:0, 4:0, 5:0, 6:0, 7:0, 8:0}

        for d in data_l:
            data[d] += 1

        for _ in range(iters):
            new_data = {}
            for d in data:
                if d == 0:
                    new_data[6]  = new_data.get(6, 0) + data[0]
                    new_data[8]  = new_data.get(8, 0) + data[0]
                else:
                    new_data[d-1] = new_data.get(d-1, 0) + data[d] 

            data = new_data

        return sum(data.values())

    def part2(self):
        return self.part1(iters=256)