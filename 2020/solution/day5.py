from util import Input

inp = Input()
xs = inp.get_row_data()

def solution(xs):
    
    part1, part2 = 0, 0

    seats = set()

    for x in xs:

        s_id = int(x.replace('B', '1').replace('F', '0').replace('R', '1').replace('L', '0'), 2)
        seats.add(s_id)
        part1 = max(s_id, part1)

    for i in range(100,800):
        if i not in seats:
            part2=i
            break

    return part1, part2

print(solution(xs))
