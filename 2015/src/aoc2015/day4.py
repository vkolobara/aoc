from common.solution import Solution
import hashlib

class Day(Solution):
    def __init__(self, cookie):
        super().__init__(2015, 4, cookie)

    def level1(self, inp):
        i = 0
        while True:
            result = hashlib.md5((inp[0].strip() + str(i)).encode()).hexdigest()
            if result[:5] == '00000':
                break
            i+= 1
        return str(i)

    def level2(self, inp):
        i = 0
        while True:
            result = hashlib.md5((inp[0].strip() + str(i)).encode()).hexdigest()
            if result[:6] == '000000':
                break
            i+= 1
        return str(i)