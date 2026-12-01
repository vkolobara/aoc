from aoc import Solution

class Solution(Solution):
    def __init__(self):
        super().__init__(2021, 4)
        #TODO: parse data if necessary
        self.data = self.data
        self.numbers = [int(n) for n in self.data[0].split(",")]
        self.boards_s = ''.join(self.data[2:]).split("\n\n")

        self.boards = []

        for b in self.boards_s:
            board = [[int(x.strip()) for x in y.split()] for y in b.split("\n")]
            self.boards.append(board)


    def part1(self):
        draws = 4
        flag = True
        board_index = -1
        while flag == True:
            draws += 1
            for i in range(len(self.boards)):
                board = self.boards[i]
                for j in range(len(board)):
                    if set(board[j]).issubset(set(self.numbers[:draws])):
                        flag = False
                        board_index = i
                for j in range(len(board[0])):
                    if set([row[j] for row in board]).issubset(set(self.numbers[:draws])):
                        flag = False
                        board_index = 1
        
        all_nums = set([x for y in self.boards[board_index] for x in y])
        nums = all_nums.difference(set(self.numbers[:draws]))

        return sum(nums) * self.numbers[draws-1]

    def part2(self):
        draws = 4
        boards = self.boards.copy()
        delete = []
        while len(boards) != 1:
            draws += 1
            for x in sorted(delete, reverse=True):
                del boards[x]
            delete = []
            for i in range(len(boards)):
                board = boards[i]
                for j in range(len(board)):
                    if set(board[j]).issubset(set(self.numbers[:draws])):
                        delete.append(i)
                        break
                for j in range(len(board[0])):
                    if set([row[j] for row in board]).issubset(set(self.numbers[:draws])):
                        delete.append(i)
                        break
        
        all_nums = set([x for y in boards[0] for x in y])
        nums = all_nums.difference(set(self.numbers[:draws]))

        return sum(nums) * self.numbers[draws-1]