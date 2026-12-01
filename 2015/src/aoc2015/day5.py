from common.solution import Solution
import hashlib

class Day(Solution):
    def __init__(self, cookie):
        super().__init__(2015, 5, cookie)

    def level1(self, inp):
        count = 0
        for x in inp:
            count += 1 if is_nice(x.strip()) else 0
        return str(count)

    def level2(self, inp):
        count = 0
        for x in inp:
            count += 1 if is_nice2(x.strip()) else 0
        print(count)
        return str(count)

def is_nice2(string):
    return part2_rule1(string) and part2_rule2(string)

def part2_rule1(string):
    for i in range(len(string)-3):
        s = string[i:i+2]
        if s in string[i+2:]:
            return True
    return False

def part2_rule2(string):
    for i in range(len(string)-2):
        if string[i] == string[i+2]:
            return True
    return False

def is_nice(string):
    return has_3_vowels(string) and has_duplicated_letters(string) and has_not_shit(string)

def has_3_vowels(string):
    count = 0
    for x in string:
        if x in 'aeiou':
            count+=1
            if count == 3:
                return True
    return False

def has_duplicated_letters(string):
    for i in range(len(string)-1):
        if string[i] == string[i+1]:
            return True
    return False

def has_not_shit(string):
    for i in range(len(string)-1):
        if string[i:i+2] in ['ab','cd','pq','xy']:
            return False
    return True