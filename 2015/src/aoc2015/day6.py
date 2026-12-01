from common.solution import Solution
import hashlib

class Day(Solution):
    def __init__(self, cookie):
        super().__init__(2015, 6, cookie)

    def level1(self, inp):
        grid = set()
        for c in inp:
            (start, end) = parse(c.strip())
            if c.startswith('turn on'):
                for (x,y) in [(x,y) for x in range(start[0], end[0]+1) for y in range(start[1], end[1]+1)]:
                    grid.add((x,y))
            elif c.startswith('turn off'):
                for (x,y) in [(x,y) for x in range(start[0], end[0]+1) for y in range(start[1], end[1]+1)]:
                    grid.discard((x,y))
            else:
                for (x,y) in [(x,y) for x in range(start[0], end[0]+1) for y in range(start[1], end[1]+1)]:
                    if (x,y) in grid:
                        grid.discard((x,y))
                    else:
                        grid.add((x,y))
        return str(len(grid))

    def level2(self, inp):
        grid = dict()
        for c in inp:
            (start, end) = parse(c.strip())
            if c.startswith('turn on'):
                for (x,y) in [(x,y) for x in range(start[0], end[0]+1) for y in range(start[1], end[1]+1)]:
                    grid[(x,y)] = grid.get((x,y), 0) + 1
            elif c.startswith('turn off'):
                for (x,y) in [(x,y) for x in range(start[0], end[0]+1) for y in range(start[1], end[1]+1)]:
                    grid[(x,y)] = max(0,grid.get((x,y), 0) - 1)
            else:
                for (x,y) in [(x,y) for x in range(start[0], end[0]+1) for y in range(start[1], end[1]+1)]:
                    grid[(x,y)] = grid.get((x,y), 0) + 2
        return str(sum(grid.values()))

def parse(s):
    end = s.split(' ')[-1].split(',')
    end = (int(end[0]), int(end[1]))
    start = s.split(' ')[-3].split(',')
    start = (int(start[0]), int(start[1]))
    return (start, end)