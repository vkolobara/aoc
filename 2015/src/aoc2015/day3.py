from common.solution import Solution

class Day(Solution):
    def __init__(self, cookie):
        super().__init__(2015, 3, cookie)

    def level1(self, inp):
        curr = (0,0)
        visited = set(curr)
        for direction in inp[0]:
            curr = _move(curr, direction)
            visited.add(curr)
        return str(len(visited))

    def level2(self, inp):
        curr = [(0,0), (0,0)]
        ix = 0
        visited = set()
        visited.add((0,0))
        for direction in inp[0]:
            curr[ix] = _move(curr[ix], direction)
            visited.add(curr[ix])
            ix = 1 - ix
        return str(len(visited))

def _move(curr, move):
    if move=='>':
        m = (1, 0)
    elif move=='<':
        m = (-1, 0)
    elif move=='v':
        m = (0, -1)
    else:
        m = (0, 1)
    return (curr[0] + m[0], curr[1] + m[1])