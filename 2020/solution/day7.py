from util import Input

inp = Input()
xs = inp.get_row_data()

def solution(xs):
    
    part1, part2 = 0, 0

    my_bag = 'shiny gold'

    bags = {}

    for x in xs:
        outer, content = x[:-1].split(' contain ')

        outer = ' '.join(outer.split(" ")[:2])

        bags[outer] = {}

        for x in content.split(", "):
            bag = x.split()
            if bag[0] == 'no':
                break
            num = int(bag[0])
            color = ' '.join(bag[1:3])

            bags[outer][color] = num

    def f_part1(bags, k, target='shiny gold'):
        if bags[k] == {}:
            return 0
        
        if target in bags[k].keys():
            return 1

        return int(any([f_part1(bags, key) for key in bags[k].keys()]))

    for k in bags.keys():
        part1 += f_part1(bags, k)

        
    def f_part2(bags, k):
        if bags[k] == {}:
            return 1

        cnt = 0
        for key in bags[k].keys():
            cnt += bags[k][key] * f_part2(bags, key)
        return cnt + 1                
    
    part2 = f_part2(bags, 'shiny gold') - 1

    return part1, part2

print(solution(xs))
