from common.solution import Solution

class Day(Solution):
    def __init__(self, cookie):
        super().__init__(2019, 4, cookie)

    def level1(self, inp):
        (start, end) = inp[0].split('-')

        cnt = 0
        for i in range(int(start), int(end)):
            cnt += 1 if criteria(str(i)) else 0

        return str(cnt)

       
    def level2(self, inp):
        (start, end) = inp[0].split('-')

        cnt = 0
        for i in range(int(start), int(end)):
            cnt += 1 if criteria2(str(i)) else 0

        return str(cnt)

def criteria(password):
    has_double = False
    last = password[0]

    for x in password[1:]:
        if x == last:
            has_double=True
        if int(x) < int(last):
            return False
        last = x

    return has_double


def criteria2(password):
    has_double = False
    last = password[0]
    last_double = ''
    flag = True

    for x in password[1:]:
        if x == last and flag:
            has_double = (last_double!=x)
            last_double = x
        elif has_double:
            flag = False
        if int(x) < int(last):
            return False
        last = x

    return has_double
