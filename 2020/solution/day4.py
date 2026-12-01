from util import Input

inp = Input()
xs = inp.get_raw_data()

xs = xs.split("\n\n")

keys = set(['byr', 'iyr', 'eyr', 'hgt', 'hcl', 'ecl', 'pid'])

valid = {

    'byr'

}

import re

def solution(xs):
    
    part1, part2 = 0, 0

    for x in xs:
        passport = x.split()

        passport = {p.split(":")[0]: p.split(":")[1].strip() for p in passport}

        if keys.issubset(passport.keys()):
            part1 += 1

            byr = int(passport['byr'])
            iyr = int(passport['iyr'])
            eyr = int(passport['eyr'])
            hgt = passport['hgt']
            hcl = passport['hcl']
            ecl = passport['ecl']
            pid = passport['pid']

            valid = byr >= 1920 and byr <= 2002

            valid = valid and (iyr >= 2010 and iyr <= 2020)

            valid = valid and (eyr >= 2020 and eyr <= 2030)
    
    
            if 'cm' == hgt[-2:]:
                height_num = int(hgt[:-2])
                valid = valid and (height_num >= 150 and height_num <= 193)
            elif 'in' == hgt[-2:]:
                height_num = int(hgt[:-2])
                valid = valid and (height_num >= 59 and height_num <= 76)
            else:
                valid = False

            valid = valid and bool(re.fullmatch('#[0-9a-f]{6}',hcl))
            valid = valid and (ecl in ['amb', 'blu', 'brn', 'gry', 'grn', 'hzl', 'oth'])
            valid = valid and bool(re.fullmatch('[0-9]{9}', pid))

            if valid:
                part2 += 1


    return part1, part2

print(solution(xs))