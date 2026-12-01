import importlib
import os

year = 2015
day = 8
COOKIE = os.environ['AOC_COOKIE']

module = importlib.import_module('aoc{}.day{}'.format(year, day))

solution = module.Day(COOKIE)
solution.solve()
