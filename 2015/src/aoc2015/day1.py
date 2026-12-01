from common.solution import Solution

class Day(Solution):
    def __init__(self, cookie):
        super().__init__(2015, 1, cookie)

    def level1(self, inp):
        suma = 0
        for x in inp[0]:
            suma += 1 if x=='(' else -1 
        return str(suma)

    def level2(self, inp):
        suma = 0
        index = 0
        for x in inp[0]:
            suma += 1 if x=='(' else -1 
            if suma == -1:
                return str(index+1)
            index+=1