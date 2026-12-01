from util import Input

inp = Input()
xs = inp.get_row_data()

def fnd_sum(lst, target):
    visited = set()
    for x in lst:
        if x in visited:
            return True
        visited.add(target-x)

    return False


def solution(xs):
    
    part1, part2 = 0, 0

    length = 25

    for i in range(length, len(xs)-1):
        lst = xs[i-length:i]

        if not fnd_sum(lst, xs[i]):
            part1 = xs[i]
            break

    for i in range(len(xs)):
        curr_sum = curr_min = curr_max = xs[i]

        ix = i+1
        while curr_sum < part1:
            x = xs[ix]
            curr_sum += x
            curr_min = min(curr_min, x)
            curr_max = max(curr_max, x)
            ix+=1
        if curr_sum == part1:
            part2 = curr_min + curr_max
            break
        
    return part1, part2


xs = [int(x) for x in xs]


print(solution(xs))
