from aoc import Solution

class Solution(Solution):
    def __init__(self):
        super().__init__(2021, 5)
        #TODO: parse data
#         self.data = """0,9 -> 5,9
# 8,0 -> 0,8
# 9,4 -> 3,4
# 2,2 -> 2,1
# 7,0 -> 7,4
# 6,4 -> 2,0
# 0,9 -> 2,9
# 3,4 -> 1,4
# 0,0 -> 8,8
# 5,5 -> 8,2""".splitlines()
        self.data = [x.strip().split(" -> ") for x in self.data]


    def part1(self):
        m = {}
        for row in self.data:
            x1,y1 = row[0].split(",")
            x1,y1 = int(x1), int(y1)
            x2,y2 = row[1].split(",")
            x2,y2 = int(x2), int(y2)

            if x1 == x2:
                step = 1 if y2 > y1 else -1
                for i in range(y1, y2+step, step):
                    m[(x1,i)] = m.get((x1,i), 0) + 1
            elif y1 == y2:
                step = 1 if x2 > x1 else -1
                for i in range(x1, x2+step, step):
                    m[(i,y1)] = m.get((i,y1), 0) + 1

        return len([v for v in m.values() if v > 1])

    def part2(self):
        m = {}
        for row in self.data:
            x1,y1 = row[0].split(",")
            x1,y1 = int(x1), int(y1)
            x2,y2 = row[1].split(",")
            x2,y2 = int(x2), int(y2)

            if x1 == x2:
                step = 1 if y2 > y1 else -1
                for i in range(y1, y2+step, step):
                    m[(x1,i)] = m.get((x1,i), 0) + 1
            elif y1 == y2:
                step = 1 if x2 > x1 else -1
                for i in range(x1, x2+step, step):
                    m[(i,y1)] = m.get((i,y1), 0) + 1
            else:
                stepx = 1 if x2 > x1 else -1
                stepy = 1 if y2 > y1 else -1
                for (x,y) in zip(range(x1, x2+stepx, stepx), range(y1, y2+stepy, stepy)):
                    m[(x,y)] = m.get((x,y), 0) + 1

        return len([v for v in m.values() if v > 1])
