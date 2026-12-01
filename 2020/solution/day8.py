from util import Input

inp = Input()
xs = inp.get_row_data()

def solution(xs):
    
    part1, part2 = 0, 0

        
    part1, _ = run(xs)

    for ix in range(len(xs)):

        xs_copy = xs.copy()
        if xs[ix].startswith('nop'):
            xs_copy[ix] = xs_copy[ix].replace('nop', 'jmp')
            
        elif xs[ix].startswith('jmp'):
            xs_copy[ix] = xs_copy[ix].replace('jmp', 'nop')

        part2, terminated = run(xs_copy)
        if terminated:
            break

    return part1, part2

def run(program):

    visited = set()

    ix = 0
    acc = 0

    terminated = True

    while ix < len(program):
        if ix in visited:
            terminated = False
            break


        visited.add(ix)
        x = program[ix]
        op, val = x.split()
        if op == 'acc':
            acc = eval(f'acc{val}')
            ix += 1
        elif op == 'nop':
            ix += 1
        elif op == 'jmp':
            ix = eval(f'ix{val}')

    return acc, terminated

print(solution(xs))
