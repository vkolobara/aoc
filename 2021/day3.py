from aoc import Solution

class Solution(Solution):
    def __init__(self):
        super().__init__(2021, 3)

        #TODO: parse data if necessary
        self.data = [x.strip() for x in self.data]
#         self.data = """00100
# 11110
# 10110
# 10111
# 10101
# 01111
# 00111
# 11100
# 10000
# 11001
# 00010
# 01010""".splitlines()

    def part1(self):
        gamma = ''
        eps = ''

        for i in range(len(self.data[0])):
            count = 0
            for row in self.data:
                row = row
                if row[i] == '1':
                    count+=1
            if count >= len(self.data)//2:
                gamma += '1'
                eps += '0'
            else:
                gamma += '0'
                eps += '1'

        gamma = int(gamma, 2)
        eps = int(eps, 2)

        return gamma*eps

    def part2(self):
        co2 = ''
        o2 = ''
        data_co2 = self.data.copy()
        data_o2 = self.data.copy()

        abort_co2 = False
        abort_o2 = False

        for j in range(len(self.data[0])):
            if len(data_co2) == 1:
                co2 = data_co2[0]
                abort_co2 = True

            count = 0
            
            if not abort_co2:

                for i in range(len(data_co2)):
                    if data_co2[i][j] == '1':
                        count+=1

                if 2*count >= len(data_co2):
                    data_co2 = [x for x in data_co2 if x[j] == '1']
                    co2 += '1'
                else:
                    data_co2 = [x for x in data_co2 if x[j] == '0']
                    co2 += '0'

            if len(data_o2) == 1:
                o2 = data_o2[0]
                abort_o2 = True
            if not abort_o2:

                count = 0


                for i in range(len(data_o2)):
                    if data_o2[i][j] == '1':
                        count+=1
                if 2*count < len(data_o2):
                    data_o2 = [x for x in data_o2 if x[j] == '1']
                    o2 += '1'
                else:
                    data_o2 = [x for x in data_o2 if x[j] == '0']
                    o2 += '0'


        co2 = int(co2,2)
        o2 = int(o2,2)

        return co2*o2

