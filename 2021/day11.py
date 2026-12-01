from aoc import Solution
import copy

class Solution(Solution):
    def __init__(self):
        super().__init__(2021, 11)
        #TODO: parse data
#         self.data = """5483143223
# 2745854711
# 5264556173
# 6141336146
# 6357385478
# 4167524645
# 2176841721
# 6882881134
# 4846848554
# 5283751526""".splitlines()
        self.data = [[int(y) for y in x.strip()] for x in self.data]


    @staticmethod
    def neighbours(pos):
        n = []

        if pos[0] != 0:
            n.append((pos[0]-1, pos[1]))
        if pos[0] != 9:
            n.append((pos[0]+1, pos[1]))
        if pos[0] != 0 and pos[1] != 0:
            n.append((pos[0]-1, pos[1]-1))
        if pos[0] != 9 and pos[1] != 9:
            n.append((pos[0]+1, pos[1]+1))
        if pos[1] != 0:
            n.append((pos[0], pos[1]-1))
        if pos[1] != 9:
            n.append((pos[0], pos[1]+1))
        if pos[0] != 0 and pos[1] != 9:
            n.append((pos[0]-1, pos[1]+1))
        if pos[0] != 9 and pos[1] != 0:
            n.append((pos[0]+1, pos[1]-1))

        return n

    @staticmethod
    def flash(pos, d, flashed):
        d[pos[0]][pos[1]] += 1

        if d[pos[0]][pos[1]] > 9 and pos not in flashed:
            ns = Solution.neighbours(pos)
            flashed.add(pos)

            for n in ns:
                d[n[0]][n[1]] +=1

            return 1 + sum(Solution.flash(n, d, flashed) for n in ns if d[n[0]][n[1]] > 9 and n not in flashed)
        else:
            return 0


    def part1(self):
        d = copy.deepcopy(self.data)
        flashes = 0

        for _ in range(100):
            flashed = set()

            for i in range(len(self.data)):
                for j in range(len(self.data[0])):
                    flashes += Solution.flash((i, j), d, flashed)

            for x in flashed:
                d[x[0]][x[1]] = 0

        return flashes

    def part2(self):
        d = copy.deepcopy(self.data)
        flashes = 0
        step = 0
        
        while True:
            step += 1
            flashed = set()

            for i in range(len(self.data)):
                for j in range(len(self.data[0])):
                    flashes += Solution.flash((i, j), d, flashed)

            for x in flashed:
                d[x[0]][x[1]] = 0

            if len(flashed) == len(self.data) * len(self.data[0]):
                break

        return step