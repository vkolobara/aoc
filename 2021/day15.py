from aoc import Solution


class Solution(Solution):
    def __init__(self):
        super().__init__(2021, 15)
        #TODO: parse data

#         self.data = """1163751742
# 1381373672
# 2136511328
# 3694931569
# 7463417111
# 1319128137
# 1359912421
# 3125421639
# 1293138521
# 2311944581""".splitlines()

        self.graph = {}

        for y in range(len(self.data)):
            for x in range(len(self.data[y].strip())):
                self.graph[(x, y)] = self.data[y][int(x)]


    @staticmethod
    def neighbours(pos, max_val=99):
        n = []

        if pos[0] != 0:
            n.append((pos[0]-1, pos[1]))
        if pos[0] != max_val:
            n.append((pos[0]+1, pos[1]))
        if pos[1] != 0:
            n.append((pos[0], pos[1]-1))
        if pos[1] != max_val:
            n.append((pos[0], pos[1]+1))

        return n


    def part1(self):
        unvisited = set(self.graph.keys())

        distance = {}
        for key in self.graph.keys():
            distance[key] = 99999999999999999999999999

        pos = (0,0)
        distance[(0,0)] = 0

        while unvisited != set():
            ns = Solution.neighbours(pos)

            for n in ns:
                p = int(self.graph[n])
                d = int(distance[pos])

                if d + p < distance[n]:
                    distance[n] = d + p

            unvisited.remove(pos)
            min_val = 99999999999999999999999999
            new_pos = ()

            for k, v in distance.items():
                v = int(v)
                if v < min_val and k in unvisited:
                    new_pos = k
                    min_val = v

            if min_val == 99999999999999999999999999:
                break
        
            if pos == (99, 99):
                break

            pos = new_pos

        return distance[(99,99)]

    def part2(self):
        return 0