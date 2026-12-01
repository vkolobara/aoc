from aoc import Solution

class Solution(Solution):
    def __init__(self):
        super().__init__(2021, 13)

        self.data = [x for x in self.data if x.strip() != '']

        self.dots = set([(int(x.strip().split(',')[0]), int(x.strip().split(',')[1])) for x in self.data if not x.startswith('f')])
        self.folds = [x.strip() for x in self.data if x.startswith('f')]

    def part1(self):
        points = set(self.dots.copy())

        for f in self.folds:
            max_x = max([x[0] for x in points])
            max_y = max([x[1] for x in points])
            axis, num = f.split(" ")[2].split('=')

            num = int(num)

            for p in points.copy():
                if axis == 'y':
                    if p[1] > num:
                        points.remove(p)
                        points.add((p[0], num - (p[1] - num)))
                if axis == 'x':
                    if p[0] > num:
                        points.remove(p)
                        points.add((num - (p[0] - num), p[1]))
            break

        return len(points)

    def part2(self):
        points = set(self.dots.copy())

        for f in self.folds:
            max_x = max([x[0] for x in points])
            max_y = max([x[1] for x in points])
            axis, num = f.split(" ")[2].split('=')

            num = int(num)

            for p in points.copy():
                if axis == 'y':
                    if p[1] > num:
                        points.remove(p)
                        points.add((p[0], num - (p[1] - num)))
                if axis == 'x':
                    if p[0] > num:
                        points.remove(p)
                        points.add((num - (p[0] - num), p[1]))

        max_x = max([x[0] for x in points])
        max_y = max([x[1] for x in points])

        res = '\n'

        for y in range(max_y+1):
            for x in range(max_x+1):
                res += '#' if (x, y) in points else ' '
            res += '\n'


        return res