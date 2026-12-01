class Instruction(object):
    def execute(self, program, args):
        pass

class AddInstruction(Instruction):
    numargs = 3
    def execute(self, program, args):
        args[2].value = args[0].value + args[1].value
        program.set_value(args[2])
        program.update_pc(self.numargs)

class MultiplyInstruction(Instruction):
    numargs = 3
    def execute(self, program, args):
        args[2].value = args[0].value * args[1].value
        program.set_value(args[2])
        program.update_pc(self.numargs)

class InputInstruction(Instruction):
    numargs = 1
    def execute(self, program, args):
        args[0].value = program.get_input()
        program.set_value(args[0])
        program.update_pc(self.numargs)

class OutputInstruction(Instruction):
    numargs = 1
    def execute(self, program, args):
        program.get_value(args[0])
        program.output = args[0].value
        program.update_pc(self.numargs)

class JumpIfTrueInstruction(Instruction):
    numargs = 2
    def execute(self, program, args):
        if args[0].value != 0:
            program.set_pc(args[1].value)
        else:
            program.update_pc(self.numargs)

class JumpIfFalseInstruction(Instruction):
    numargs = 2
    def execute(self, program, args):
        if args[0].value == 0:
            program.set_pc(args[1].value)
        else:
            program.update_pc(self.numargs)

class LessThanInstruction(Instruction):
    numargs = 3
    def execute(self, program, args):
        args[2].value = 1 if args[0].value < args[1].value else 0
        program.set_value(args[2])
        program.update_pc(self.numargs)

class EqualsInstruction(Instruction):
    numargs = 3
    def execute(self, program, args):
        args[2].value = 1 if args[0].value == args[1].value else 0
        program.set_value(args[2])
        program.update_pc(self.numargs)

class AdjustRelativeBaseInstruction(Instruction):
    numargs = 1
    def execute(self, program, args):
        program.relative_base += args[0].value
        program.update_pc(self.numargs)

class HaltInstruction(Instruction):
    numargs = 0
    def execute(self, program, args):
        program.halted = True
        program.update_pc(self.numargs)

class Argument(object):
    def __init__(self, address, value):
        self.address = address
        self.value = value

    def __str__(self):
        return str((self.address, self.value))

    def __repr__(self):
        return str((self.address, self.value))

    @staticmethod
    def parse_args(program, numargs):
        modes = [0,0,0]
        inp = str(program.program[program.pc])

        if len(inp) > 2:
            for j in range(len(inp) - 2):
                modes[j] = int(inp[len(inp) - 3 - j])

        for i in range(numargs):
            if modes[i] == 1:
                address = program.pc + i + 1
            elif modes[i] == 2:
                address = program.relative_base + program.program[program.pc + i + 1]
            else:
                address = program.program[program.pc + i + 1]
            arg = Argument(address, 0)
            program.get_value(arg)
            yield arg

class IntCode(object):
    def __init__(self, program, inputs):
        self.program = program
        self.inputs = inputs[::-1]
        self.input_algo = None
        self.halted = False
        self.pc = 0
        self.output = None
        self.relative_base = 0
        self.memory = {}

    def update_pc(self, numargs):
        self.pc += numargs + 1

    def set_pc(self, new_pc):
        self.pc = new_pc

    def _parse_instruction(self):
        opcode = self.program[self.pc] % 100
        if opcode == 1:
            return AddInstruction()
        elif opcode == 2:
            return MultiplyInstruction()
        elif opcode == 3:
            return InputInstruction()
        elif opcode == 4:
            return OutputInstruction()
        elif opcode == 5:
            return JumpIfTrueInstruction()
        elif opcode == 6:
            return JumpIfFalseInstruction()
        elif opcode == 7:
            return LessThanInstruction()
        elif opcode == 8:
            return EqualsInstruction()
        elif opcode == 9:
            return AdjustRelativeBaseInstruction()
        else:
            return HaltInstruction()

    def add_input(self, value):
        self.inputs = [value] + self.inputs

    def run_instruction(self):
        self.output = None
        while not self.halted and self.output is None:
            instruction = self._parse_instruction()
            args = list(Argument.parse_args(self, instruction.numargs))
            instruction.execute(self, args)

    def run_program(self):
        output = None
        while not self.halted:
            self.run_instruction()
            if self.output is not None:
                output = self.output
        self.output = output

    def get_value(self, arg):
        if arg.address >= len(self.program):
            arg.value = self.memory.get(arg.address, 0)
        else:
            arg.value = self.program[arg.address]
        
    def get_input(self):
        return self.inputs.pop() if self.inputs else self.input_algo()

    def set_value(self, arg):
        if arg.address >= len(self.program):
            self.memory[arg.address] = arg.value
        else:
            self.program[arg.address] = arg.value