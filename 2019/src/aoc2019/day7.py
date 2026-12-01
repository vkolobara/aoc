from common.solution import Solution
import itertools
from common.intcode import IntCode

class Day(Solution):
    def __init__(self, cookie):
        super().__init__(2019, 7, cookie)

    def level1(self, inp):
        inp = [int(i) for i in inp[0].split(',')]
        vals = []
        for phase in itertools.permutations(range(5)):
            vals.append(run_program(inp,phase))
        
        return str(max(vals))

    def level2(self, inp):
        inp = [int(i) for i in inp[0].split(',')]
        vals = []
        for phase in itertools.permutations(range(5,10)):
            vals.append(run_program2(inp,phase))
        
        return str(max(vals))


def run_program(inputs, phase):
    out = 0
    for p in phase:
        program = IntCode(inputs.copy(), [p, out])
        program.run_program()
        out = program.output
    return out

def run_program2(inputs, phase):
    out = 0
    programs = [IntCode(inputs.copy(), [p]) for p in phase]
    while all(not program.halted for program in programs):
        for program in programs:
            program.add_input(out)
            program.run_instruction()
            if not program.halted:
                out = program.output
    return out