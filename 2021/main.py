from importlib import import_module
import sys


day = import_module(f'day{sys.argv[1]}')

day.Solution().solve()
