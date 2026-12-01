from common.solution import Solution
from common.intcode import IntCode

class Day(Solution):
    def __init__(self, cookie):
        super().__init__(2019, 9, cookie)

    def level1(self, inp):
        inp = [int(i) for i in inp[0].split(',')]
        program = IntCode(inp, [1])
        program.run_program()
        return str(program.output)


    def level2(self, inp):
        inp = [int(i) for i in inp[0].split(',')]
        program = IntCode(inp, [2])
        program.run_program()
        return str(program.output)