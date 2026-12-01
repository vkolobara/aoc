from common.solution import Solution
import numpy as np

class Day(Solution):
    def __init__(self, cookie):
        super().__init__(2019, 10, cookie)

    def level1(self, inp):
        _, visible = asteroids1(inp)
        return str(len(visible))

    def level2(self, inp):
        pos, _ = asteroids1(inp)
        asteroid200 = asteroids2(inp, pos)
        return str(asteroid200[0] + asteroid200[1] * 100)

def asteroids1(mp):
    astrds = []
    for i in range(len(mp)):
        for j in range(len(mp[i])):
            field = mp[i][j]
            if field == '#':
                astrds.append((i,j))

    visible = {}
    for i in range(len(astrds)):
        a1 = astrds[i]
        if a1 not in visible:
            visible[a1] = set()
        for j in range(len(astrds)):
            a2 = astrds[j]
            if a1 == a2:
                continue
            diff = (a2[0] - a1[0], a2[1] - a1[1])
            norm = np.linalg.norm(diff)
            normal_diff = (round(diff[0] / norm,4), round(diff[1] / norm,4))
                
            visible[a1].add(normal_diff)

    pos = max(visible, key=lambda x: len(visible[x]))
    return pos, visible[pos]

def asteroids2(mp, pos):
    astrds = []
    for i in range(len(mp)):
        for j in range(len(mp[0])):
            field = mp[i][j]
            if field == '#':
                astrds.append((i,j))

    visible = {}
    a1 = pos
    for j in range(len(astrds)):
        a2 = astrds[j]
        if a1 == a2:
            continue
        diff = (a2[0] - a1[0], a2[1] - a1[1])
        norm = np.linalg.norm(diff)
        normal_diff = (round(diff[0] / norm,4), round(diff[1] / norm,4))
        if normal_diff not in visible:
            visible[normal_diff] = []

        visible[normal_diff].append((a2,norm))

    vectors = []
    for d in visible.keys():
        visible[d] = sorted(visible[d], key=lambda x: x[1])[::-1]
        vectors.append(d)

    vectors = sorted(vectors, key=lambda x: cart2pol(*x)[1])[::-1]

    cnt = 0
    curr = None
    flag = True
    while flag:
        for v in vectors:
            if len(visible[v]) > 0:
                curr = visible[v].pop()
                cnt += 1
            if cnt == 200:
                flag = False
                break

    return curr[0]

def cart2pol(x, y):
    rho = np.sqrt(x**2 + y**2)
    phi = np.arctan2(y, x)
    return(rho, phi)