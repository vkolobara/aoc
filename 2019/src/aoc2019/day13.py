from common.solution import Solution
from common.intcode import IntCode

class Day(Solution):
    def __init__(self, cookie):
        super().__init__(2019, 13, cookie)

    def level1(self, inp):
        program = [int(i) for i in inp[0].split(',')]
        mp = run_program(program)
        res = len([value for value in mp.values() if value == 2])
        return str(res)

    def level2(self, inp):
        program = [int(i) for i in inp[0].split(',')]
        points = play_game(program)
        return str(points)

def play_game(program):
    program[0] = 2
    prog = IntCode(program, [])
    mp = {}
    paddle_pos = None
    ball_pos = None
    # BUILD MAP
    while not prog.halted:
        prog.run_instruction()
        x = prog.output
        prog.run_instruction()
        y = prog.output
        prog.run_instruction()
        idx = prog.output
        if x == -1 and y == 0:
            break
        mp[x,y] = idx
        if idx == 4:
            ball_pos = x
        if idx == 3:
            paddle_pos = x

    # PLAY GAME
    prog.input_algo = lambda: (ball_pos > paddle_pos) - (ball_pos < paddle_pos)
    while not prog.halted:
        prog.run_instruction()
        x = prog.output
        prog.run_instruction()
        y = prog.output
        prog.run_instruction()
        idx = prog.output
        if idx == 4:
            ball_pos = x
        elif idx == 3:
            paddle_pos = x
        if x == -1 and y == 0:
            points = idx
    return points

def run_program(program):
    prog = IntCode(program, [])
    mp = {}
    while not prog.halted:
        prog.run_instruction()
        x = prog.output
        prog.run_instruction()
        y = prog.output
        prog.run_instruction()
        idx = prog.output
        mp[x,y] = idx

    return mp