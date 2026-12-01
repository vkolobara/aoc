from aoc import Solution

class Solution(Solution):
    def __init__(self):
        super().__init__(2021, 9)

        self.data = [[int(y) for y in x.strip()] for x in self.data]
        # self.data = [16,1,2,0,4,2,7,1,2,14]

    def part1(self):
        risk_level = 0

        for j in range(len(self.data[0])):
            for i in range(len(self.data)):
                neighbors = Solution.neighbors(i, j, len(self.data)-1, len(self.data[0])-1)
                if all([self.data[i][j] < self.data[n[0]][n[1]] for n in neighbors]):
                    risk_level += 1 + self.data[i][j]

        return risk_level

    @staticmethod
    def neighbors(i, j, size_i, size_j):
        vals = []
        if i!=0:
            vals.append((i-1,j),)
        if j!=0:
            vals.append((i, j-1),)
        if i!=size_i:
            vals.append((i+1, j),)
        if j!=size_j:
            vals.append((i, j+1),)
        return vals

    def part2(self):

        low_points = []
        
        for j in range(len(self.data[0])):
            for i in range(len(self.data)):
                neighbors = Solution.neighbors(i, j, len(self.data)-1, len(self.data[0])-1)
                if all([self.data[i][j] < self.data[n[0]][n[1]] for n in neighbors]):
                    low_points.append((i,j))


        basins = []

        for point in low_points:
            visited = set()
            queue = set([point])
            count = 0

            while queue:
                s = queue.pop()
                neighbors = Solution.neighbors(s[0], s[1], len(self.data)-1, len(self.data[0])-1)
                for n in neighbors:
                    if n not in visited and self.data[n[0]][n[1]] != 9:
                        count += 1
                        visited.add(n)
                        queue.add(n)

            basins.append(count)

        import math
        return math.prod(sorted(basins, reverse=True)[:3])