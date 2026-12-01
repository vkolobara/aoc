class Solution(object):

    def __init__(self, year, day, test=False):
        extra_path = ''
        if test:
            extra_path="_test"
        with open(f'data/{year}/{day}/input{extra_path}') as f:
            self.data = f.readlines()

    def part1(self):
        pass

    def part2(self):
        pass

    def solve(self):
        print(f'Part1: {self.part1()}')
        print(f'Part2: {self.part2()}')