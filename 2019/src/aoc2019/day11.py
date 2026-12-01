from common.solution import Solution
from common.intcode import IntCode

class Day(Solution):
    def __init__(self, cookie):
        super().__init__(2019, 11, cookie)

    def level1(self, inp):
        program = [int(i) for i in inp[0].split(',')]
        return str(robot(program, 0)[1])

    def level2(self, inp):
        program = [int(i) for i in inp[0].split(',')]
        mp, _ = robot(program, 1)
        minx = min(mp, key=lambda x: x[0])[0]
        miny = min(mp, key=lambda x: x[1])[1]
        maxx = max(mp, key=lambda x: x[0])[0]
        maxy = max(mp, key=lambda x: x[1])[1]
        for i in range(minx, maxx):
            for j in range(miny, maxy):
                val = mp.get((i, j), 0)
                symb = ' '
                if val == 1:
                    symb = '#'
                print(symb,end='')
            print()
        pass

def robot(program, starting_panel):
    mp = {}
    cnt_change = 0
    pos = (0, 0)
    mp[pos] = starting_panel
    d = (0, -1)
    prog = IntCode(program, [starting_panel])
    while not prog.halted:
        prog.run_instruction()
        color = prog.output
        prog.run_instruction()
        direction = prog.output

        if mp.get(pos, 0) != color:
            if pos not in mp:
                cnt_change += 1
            mp[pos] = color

        if direction == 0:
            if d == (0, 1):
                d = (-1, 0)
            elif d == (-1, 0):
                d = (0, -1)
            elif d == (0, -1):
                d = (1, 0)
            elif d == (1, 0):
                d = (0, 1)
        else:
            if d == (0, 1):
                d = (1, 0)
            elif d == (1, 0):
                d = (0, -1)
            elif d == (0, -1):
                d = (-1, 0)
            elif d == (-1, 0):
                d = (0, 1)
        pos = (pos[0] + d[0], pos[1] + d[1])

        prog.add_input(mp.get(pos, 0))
    return mp, cnt_change