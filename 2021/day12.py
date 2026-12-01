from aoc import Solution

from collections import defaultdict

class Solution(Solution):
    def __init__(self):
        super().__init__(2021, 12)
        #TODO: parse data

        self.graph = defaultdict(set)

        for x in self.data:
            src,dest = x.strip().split("-")
            self.graph[src].add(dest)
            self.graph[dest].add(src)

        # self.data = [int(x) for x in self.data]


    @staticmethod
    def dfs(graph, visited, node):
        if node == 'end':
            return 1

        if node[0].isupper() or node not in visited:
            visited.add(node)
            return sum([Solution.dfs(graph, visited.copy(), n) for n in graph[node]])

        return 0

    def part1(self):
        return Solution.dfs(self.graph, set(), 'start')

    @staticmethod
    def dfs2(graph, visited, node, small=False):
        if node == 'end':
            return 1

        if node in visited:
            if node == 'start':
                return 0
            if node[0].islower():
                if small:
                    return 0
                else:
                    small = True
            

        visited.add(node)

        return sum([Solution.dfs2(graph, visited.copy(), n, small) for n in graph[node]])

    def part2(self):
        return Solution.dfs2(self.graph, set(), 'start')
