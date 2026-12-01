from common.solution import Solution
from common.intcode import IntCode

class Day(Solution):
    def __init__(self, cookie):
        super().__init__(2019, 5, cookie)

    def level1(self, inp):
        inputs = inp[0].split(',')
        inputs = [int(inp) for inp in inputs]
        out = run_program(inputs, 1)

        return out
        

    def level2(self, inp):
        inputs = inp[0].split(',')
        inputs = [int(inp) for inp in inputs]
        out = run_program(inputs, 5)

        return out

def run_program(inputs, inp):
    program = IntCode(inputs, [inp])
    program.run_program()
    return str(program.output)