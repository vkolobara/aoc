from aoc import Solution

class Solution(Solution):
    def __init__(self):
        super().__init__(2021, 10)
        #TODO: parse data

        # self.data = [int(x) for x in self.data]



    def part1(self):

        pairs = {
            '(': ')',
            '{': '}',
            '[': ']',
            '<': '>'
        }

        count = 0

        for row in self.data:

            stack = []
            for x in row.strip():
                if x in ['(', '{', '[', '<']:
                    stack.append(x)
                elif x in [')', '}', ']', '>']:
                    val = stack.pop()
                    if pairs[val] != x:
                        if x == ')':
                            count += 3
                            break
                        if x == ']':
                            count += 57
                            break
                        if x == '}':
                            count += 1197
                            break
                        if x == '>':
                            count += 25137
                            break

        return count

    def part2(self):
        pairs = {
            '(': ')',
            '{': '}',
            '[': ']',
            '<': '>'
        }

        values = {
            '(': 1,
            '[': 2,
            '{': 3,
            '<': 4
        }

        for row in self.data[:]:
            stack = []
            for x in row.strip():
                if x in ['(', '{', '[', '<']:
                    stack.append(x)
                elif x in [')', '}', ']', '>']:
                    val = stack.pop()
                    if pairs[val] != x:
                        self.data.remove(row)

        count = 0

        scores = []

        for row in self.data:
            score = 0
            stack = []
            for x in row.strip():
                if x in ['(', '{', '[', '<']:
                    stack.append(x)
                elif x in [')', '}', ']', '>']:
                    stack.pop()
            
            while stack != []:
                score = score * 5 
                score += values[stack.pop()]
            
            scores.append(score)

        return sorted(scores)[len(scores)//2]