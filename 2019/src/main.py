import importlib
import os
from common.intcode import IntCode

year = 2019
day = 13
COOKIE = os.environ['AOC_COOKIE']

module = importlib.import_module('aoc{}.day{}'.format(year, day))

solution = module.Day(COOKIE)
solution.solve()