from aoc import Solution

class Solution(Solution):
    def __init__(self):
        super().__init__(2021, 8)

#         self.data = """be cfbegad cbdgef fgaecd cgeb fdcge agebfd fecdb fabcd edb | fdgacbe cefdb cefbgd gcbe
# edbfga begcd cbg gc gcadebf fbgde acbgfd abcde gfcbed gfec | fcgedb cgb dgebacf gc
# fgaebd cg bdaec gdafb agbcfd gdcbef bgcad gfac gcb cdgabef | cg cg fdcagb cbg
# fbegcd cbd adcefb dageb afcb bc aefdc ecdab fgdeca fcdbega | efabcd cedba gadfec cb
# aecbfdg fbg gf bafeg dbefa fcge gcbea fcaegb dgceab fcbdga | gecf egdcabf bgf bfgea
# fgeab ca afcebg bdacfeg cfaedg gcfdb baec bfadeg bafgc acf | gebdcfa ecba ca fadegcb
# dbcfg fgd bdegcaf fgec aegbdf ecdfab fbedc dacgb gdcebf gf | cefg dcbef fcge gbcadfe
# bdfegc cbegaf gecbf dfcage bdacg ed bedf ced adcbefg gebcd | ed bcgafe cdgba cbgef
# egadfb cdbfeg cegd fecab cgb gbdefca cg fgcdab egfdb bfceg | gbdfcae bgc cg cgb
# gcafb gcf dcaebfg ecagb gf abcdeg gaef cafbge fdbac fegbdc | fgae cfgab fg bagce""".splitlines()

        self.data = [x.split(" | ") for x in self.data]
        # self.data = [int(x) for x in self.data[0].strip().split(",")]
        # self.data = [16,1,2,0,4,2,7,1,2,14]

    def part1(self):

        count = 0

        for row in self.data:
            for x in row[1].split(' '):
                if len(x.strip()) in [2,3,4,7]:
                    count += 1

        return count

    def part2(self):
        count = 0

        '''
        d,a,b,c,g,e,f
         dddd
        e    a
        e    a
         ffff
        g    b
        g    b
         cccc
        '''

        segments = {
            0: [0,1,2,3,4,5],
            1: [1,2],
            2: [0,1,3,4,6],
            3: [0,1,2,3,6],
            4: [1,2,5,6],
            5: [0,2,3,5,6],
            6: [0,2,3,4,5,6],
            7: [0,1,2],
            8: [0,1,2,3,4,5,6],
            9: [0,1,2,3,5,6]
        }

        for row in self.data:
            digits_representation = {}
            
            digits = [x.strip() for x in row[0].split(' ')]

            # DECODE, 1,4,7,8
            for x in digits:
                if len(x) == 2:
                    digits_representation[1] = x
                elif len(x) == 4:
                    digits_representation[4] = x
                elif len(x) == 3:
                    digits_representation[7] = x
                elif len(x) == 7:
                    digits_representation[8] = x

            for d in digits_representation.values():
                digits.remove(d)

            segment_positions = {}
            segment_positions[0] = (set(digits_representation[7]) - set(digits_representation[1])).pop()

            # DECODE 3
            for x in digits:
                if set(digits_representation[1]).issubset(set(x)) and len(x) == 5:
                    digits_representation[3] = x
                    digits.remove(x)
                    break

            segment_positions[5] = (set(digits_representation[4]) - set(digits_representation[3])).pop()

            # DECODE 3 and 5
            for x in digits:
                if len(x) == 5:
                    if segment_positions[5] in x:
                        digits_representation[5] = x
                    else:
                        digits_representation[2] = x

            digits.remove(digits_representation[5])
            digits.remove(digits_representation[2])

            segment_positions[6] = (set(digits_representation[2]).intersection(set(digits_representation[5])).intersection(set(digits_representation[4]))).pop()

            for x in digits:
                if segment_positions[6] not in x:
                    digits_representation[0] = x
                    digits.remove(x)
                    break

            segment_positions[1] = (set(digits_representation[1]).intersection(set(digits_representation[2]))).pop()

            for x in digits:
                if segment_positions[1] in x:
                    digits_representation[9] = x
                else:
                    digits_representation[6] = x

            digit = ''
            for x in row[1].split(' '):
                for d in digits_representation:
                    if sorted(digits_representation[d]) == sorted(x.strip()):
                        digit += str(d)
                        break
            count += int(digit)

        return count

