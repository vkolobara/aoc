from common.solution import Solution

class Day(Solution):
    def __init__(self, cookie):
        super().__init__(2019, 3, cookie)

    def level1(self, inp):
        p1 = inp[0]
        p2 = inp[1]

        curr = (0,0)
        l1 = set()
        l2 = set()

        for p in p1.split(','):
            if 'U' in p:
                for i in range(int(p[1:])):
                    curr = (curr[0], curr[1]+1)
                    l1.add(curr)
            elif 'D' in p:
                for i in range(int(p[1:])):
                    curr = (curr[0], curr[1]-1)
                    l1.add(curr)
            elif 'L' in p:
                for i in range(int(p[1:])):
                    curr = (curr[0]-1, curr[1])
                    l1.add(curr)
            elif 'R' in p:
                for i in range(int(p[1:])):
                    curr = (curr[0]+1, curr[1])
                    l1.add(curr)
        curr = (0,0)
        for p in p2.split(','):
            if 'U' in p:
                for i in range(int(p[1:])):
                    curr = (curr[0], curr[1]+1)
                    l2.add(curr)
            elif 'D' in p:
                for i in range(int(p[1:])):
                    curr = (curr[0], curr[1]-1)
                    l2.add(curr)
            elif 'L' in p:
                for i in range(int(p[1:])):
                    curr = (curr[0]-1, curr[1])
                    l2.add(curr)
            elif 'R' in p:
                for i in range(int(p[1:])):
                    curr = (curr[0]+1, curr[1])
                    l2.add(curr)


        intersect = l1.intersection(l2)
        minim = 1000000000
        for x in intersect:
            suma = abs(x[0]) + abs(x[1])
            if suma < minim:
                minim = suma
        return str(minim)

       
    def level2(self, inp):
        p1 = inp[0]
        p2 = inp[1]
        
        curr = (0,0)
        
        dct1 = {}
        dct2 = {}

        step = 1
        l1 = set()
        l2 = set()
        for p in p1.split(','):
            if 'U' in p:
                for i in range(int(p[1:])):
                    curr = (curr[0], curr[1]+1)
                    l1.add(curr)
                    dct1[curr] = step
                    step+=1
            if 'D' in p:
                for i in range(int(p[1:])):
                    curr = (curr[0], curr[1]-1)
                    l1.add(curr)
                    dct1[curr] = step
                    step+=1
            if 'L' in p:
                for i in range(int(p[1:])):
                    curr = (curr[0]-1, curr[1])
                    l1.add(curr)
                    dct1[curr] = step
                    step+=1
            if 'R' in p:
                for i in range(int(p[1:])):
                    curr = (curr[0]+1, curr[1])
                    l1.add(curr)
                    dct1[curr] = step
                    step+=1
        curr = (0,0)
        step = 1
        for p in p2.split(','):
            if 'U' in p:
                for i in range(int(p[1:])):
                    curr = (curr[0], curr[1]+1)
                    l2.add(curr)
                    dct2[curr] = step
                    step+=1
            if 'D' in p:
                for i in range(int(p[1:])):
                    curr = (curr[0], curr[1]-1)
                    l2.add(curr)
                    dct2[curr] = step
                    step+=1
            if 'L' in p:
                for i in range(int(p[1:])):
                    curr = (curr[0]-1, curr[1])
                    l2.add(curr)
                    dct2[curr] = step
                    step+=1

            if 'R' in p:
                for i in range(int(p[1:])):
                    curr = (curr[0]+1, curr[1])
                    l2.add(curr)
                    dct2[curr] = step
                    step+=1
        intersect = l1.intersection(l2)
        minim = 1000000000
        print(intersect)
        print(dct1, dct2)

        for x in intersect:
            suma = dct1[x] + dct2[x]
            if suma < minim:
                minim = suma
        return str(minim)