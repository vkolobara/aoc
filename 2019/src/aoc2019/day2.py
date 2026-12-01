from common.solution import Solution
import itertools
from common.intcode import IntCode

class Day(Solution):
    def __init__(self, cookie):
        super().__init__(2019, 2, cookie)

    def level1(self, inp):
        inp = [int(i) for i in inp[0].split(',')]
        return run_program(inp.copy(), 12, 2)

    def level2(self, inp):
        inp = [int(i) for i in inp[0].split(',')]
        
        for (noun, verb) in itertools.product(range(0,100), range(0,100)):
            if run_program(inp.copy(), noun, verb) == '19690720':
                return str(100*noun + verb)
        return ''


def run_program(inputs, noun, verb):
        inputs[1] = noun
        inputs[2] = verb
        program = IntCode(inputs, [])
        program.run_program()
        return str(inputs[0])
