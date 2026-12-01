from common.solution import Solution

gates = dict()

class Day(Solution):
    def __init__(self, cookie):
        super().__init__(2015, 7, cookie)

    def level1(self, inp):
        for line in inp:
            parse_line(line, gates)
        return str(execute('a'))

    def level2(self, inp):
        for line in inp:
            parse_line(line, gates)    
        print(gates)
        gates['b'] = execute('a')
        print(gates)
        return str(execute('a'))


def parse_line(line, gates):
    (left, right) = line.split('->')
    gates[right.strip()] = left.strip()

def execute(current):
    op = gates[current]
    if 'AND' in str(op):
        (l,r) = op.split('AND')
        l = get_val(l)
        r = get_val(r)
        return l & r
    elif 'OR' in str(op):
        (l,r) = op.split('OR')
        l = get_val(l)
        r = get_val(r)
        return l | r
    elif 'NOT' in str(op):
        l = op.split('NOT')[1]
        l = get_val(l)
        return 65535 - l
    elif 'LSHIFT' in str(op):
        (l,r) = op.split('LSHIFT')
        l = get_val(l)
        r = get_val(r)
        return l << r
    elif 'RSHIFT' in str(op):
        (l,r) = op.split('RSHIFT')
        l = get_val(l)
        r = get_val(r)
        return l >> r
    else:
        return get_val(op)

def get_val(val):
    if try_parse_int(val):
        return int(val)
    else:
        return execute(val.strip())

def try_parse_int(val):
    try:
        x = int(val)
        return True
    except:
        return False