from common.solution import Solution

class Day(Solution):
    def __init__(self, cookie):
        super().__init__(2015, 2, cookie)

    def level1(self, inp):
        suma = 0
        for line in inp:
            (l,w,h) = [int(x) for x in line.split('x')]
            s1 = 2*l*w
            s2 = 2*w*h
            s3 = 2*h*l
            suma += s1+s2+s3 + min(s1,s2,s3)//2
        return str(suma)

    def level2(self, inp):
        suma = 0
        for line in inp:
            (l,w,h) = [int(x) for x in line.split('x')]
            suma += min(2*l+2*w, 2*w+2*h, 2*h+2*l) + l*w*h
        return str(suma)