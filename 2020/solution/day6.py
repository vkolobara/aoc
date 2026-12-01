from util import Input

inp = Input()
xs = inp.get_raw_data()

def solution(xs):
    
    part1, part2 = 0, 0

    part1 = sum([len(set(x.replace("\n", ""))) for x in xs])
    for x in xs:
        sets = []
        for y in x.split("\n"):
            sets.append(set((y)))

        part2 += len(set.intersection(*sets))

    return part1, part2

xs = xs.split("\n\n")

print(solution(xs))
