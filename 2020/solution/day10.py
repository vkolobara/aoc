from util import Input

inp = Input()
xs = inp.get_row_data()

import math

def solution(xs):
    
    part1, part2 = 0, 0

    curr_jolt = 0

    diffs = {
        1: 0,
        2: 0,
        3: 0
    }

    xs = [0] + xs
    xs.append(xs[-1] + 3)
    for i in range(len(xs)-1):
        diffs[xs[i+1] - xs[i]] += 1

    part1 = diffs[1] * diffs[3]

    combinations = dict()
    combinations[0] = 1
    for x in xs[1:]:
        combinations[x] = sum([combinations.get(x-n, 0) for n in [1,2,3]])
    part2 = combinations[xs[-1]]

    return part1, part2

xs = [int(x) for x in xs]
xs.sort()

print(solution(xs))
