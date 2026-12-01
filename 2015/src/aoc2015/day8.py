from common.solution import Solution

gates = dict()

class Day(Solution):
    def __init__(self, cookie):
        super().__init__(2015, 8, cookie)

    def level1(self, inp):
        suma = 0
        for line in inp:
            suma += count(line.strip())
        return str(suma)

    def level2(self, inp):
        suma = 0
        for line in inp:
            suma += len(encode(line.strip())) - len(line.strip())
        return str(suma)

def encode(line):
    new_line = ''
    for i in range(len(line)):
        if line[i] == '"':
            new_line += '\\"'
        elif line[i] == '\\':
            new_line += '\\\\'
        else:
            new_line += line[i]
    new_line = '"' + new_line + '"'
    return new_line

def count(line):
    cnt = 0
    i = 1
    while i < len(line)-1:
        cnt += 1
        if line[i] == '\\':
            if line[i+1] == 'x':
                i+=4
            else:
                i+=2
        else:
            i+=1
    return len(line) - cnt