from common.solution import Solution
from math import gcd

class Day(Solution):
    def __init__(self, cookie):
        super().__init__(2019, 12, cookie)

    def level1(self, inp):
        moons = list(map(parse_row, inp))
        for _ in range(1000):
            for i in range(len(moons)):
                for j in range(i+1, len(moons)):
                    if moons[i][0][0] < moons[j][0][0]:
                        moons[i][1][0] += 1
                        moons[j][1][0] -= 1
                    if moons[i][0][1] < moons[j][0][1]:
                        moons[i][1][1] += 1
                        moons[j][1][1] -= 1
                    if moons[i][0][2] < moons[j][0][2]:
                        moons[i][1][2] += 1
                        moons[j][1][2] -= 1
                    if moons[i][0][0] > moons[j][0][0]:
                        moons[i][1][0] -= 1
                        moons[j][1][0] += 1
                    if moons[i][0][1] > moons[j][0][1]:
                        moons[i][1][1] -= 1
                        moons[j][1][1] += 1
                    if moons[i][0][2] > moons[j][0][2]:
                        moons[i][1][2] -= 1
                        moons[j][1][2] += 1
            for moon in moons:
                moon[0][0] += moon[1][0]
                moon[0][1] += moon[1][1]
                moon[0][2] += moon[1][2]
                
        E = 0
        for moon in moons:
            Ek = abs(moon[0][0]) + abs(moon[0][1]) + abs(moon[0][2])
            Ep = abs(moon[1][0]) + abs(moon[1][1]) + abs(moon[1][2])
            E += Ek * Ep
        
        return str(E)


    def level2(self, inp):
        moons = list(map(parse_row, inp))
        x = simulate(moons.copy(), 0)
        y = simulate(moons.copy(), 1)
        z = simulate(moons.copy(), 2)
        print(x,y,z)
        #LCM (x,y,z)
        pass

def parse_row(row):
    x = [int(r.split('=')[1]) for r in row[1:-1].split(',')]
    return x, [0, 0, 0]

def simulate(moons, axis):
    previous = set()
    print(moons[0])
    previous.add((moons[0][0][axis], moons[0][1][axis], moons[1][0][axis], moons[1][1][axis], moons[2][0][axis], moons[2][1][axis]))
    cnt = 0
    while True:
        for i in range(len(moons)):
            for j in range(i+1, len(moons)):
                if moons[i][0][axis] < moons[j][0][axis]:
                    moons[i][1][axis] += 1
                    moons[j][1][axis] -= 1
                if moons[i][0][axis] > moons[j][0][axis]:
                    moons[i][1][axis] -= 1
                    moons[j][1][axis] += 1
        for moon in moons:
            moon[0][axis] += moon[1][axis]

        mns = (moons[0][0][axis], moons[0][1][axis], moons[1][0][axis], moons[1][1][axis], moons[2][0][axis], moons[2][1][axis])
        cnt += 1
        if mns in previous:
            return cnt
        previous.add(mns)