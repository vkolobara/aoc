from aoc import Solution

from collections import Counter
import math

class Solution(Solution):
    def __init__(self):
        super().__init__(2021, 14)
        #TODO: parse data

#         self.data = """NNCB

# CH -> B
# HH -> N
# CB -> H
# NH -> C
# HB -> C
# HC -> B
# HN -> C
# NN -> C
# BH -> H
# NC -> B
# NB -> B
# BN -> B
# BB -> N
# BC -> B
# CC -> N
# CN -> C""".splitlines()

        self.template = self.data[0].strip()

        self.rules = dict([tuple(x.strip().split(' -> ')) for x in self.data[2:]])

    def part1(self):

        polymer = self.template
        for _ in range(10):
            new_polymer = ''
            for i in range(len(polymer)-1):
                pair = polymer[i:i+2]
                new_polymer += pair[0] + self.rules[pair]
                
            polymer = new_polymer + pair[1]

        freqs = {}

        for x in polymer:
            if x in freqs:
                freqs[x] += 1
            else:
                freqs[x] = 1

        return max(freqs.values()) - min(freqs.values())

    def part2(self):
        polymer = self.template
        freqs = Counter()
        for i in range(len(polymer)-1):
            pair = polymer[i:i+2]     
            freqs[pair] += 1

        for _ in range(40):
            f = freqs.copy()
            for pair in f:
                val = f[pair]
                freqs[pair] -= f[pair]
                freqs[pair[0] + self.rules[pair]] += val
                freqs[self.rules[pair] + pair[1]] += val

        real_freqs = Counter()
        for key, val in freqs.items():
            for k in key:
                real_freqs[k] += val

        for x in real_freqs:
            real_freqs[x] = math.ceil(real_freqs[x]/2)

        values = real_freqs.values()
        return max(values) - min(values)