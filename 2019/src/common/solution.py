from abc import ABC, abstractmethod 
from os import path, makedirs
from common.task import Task

ANSWER_BASE_PATH_TEMPLATE=path.join('output', '{year}', '{day}', 'answer', '{level}')
GUESS_BASE_PATH_TEMPLATE=path.join('output', '{year}','{day}','guess','{level}')

class Solution(ABC):
    def __init__(self, year, day, cookie):
        self.year = year
        self.day = day
        self._create_dirs()
        self.task = Task(year, day, cookie)

    @property
    def guess1(self):
        return self._read_guess(1)

    @property
    def guess2(self):
        return self._read_guess(2)

    @property
    def answer1(self):
        return self._read_answer(1)

    @property
    def answer2(self):
        return self._read_answer(2)

    def solve(self):
        inp = self.task.input

        level1 = self.level1(inp)
        print("LVL1: {}".format(level1))
        if not self.answer1:
            if level1 in self.guess1:
                raise Exception('You already tried {} as the solution for level1'.format(level1))
            self._submit(level1, 1)
        else: 
            print('Already solved level1: {}'.format(self.answer1))

        level2 = self.level2(inp)
        print("LVL2: {}".format(level2))
        if not self.answer2:
            if level2 in self.guess2:
                raise Exception('You already tried {} as the solution for level2'.format(level2))
            self._submit(level2, 2)
        else: 
            print('Already solved level2: {}'.format(self.answer2))

    def _submit(self, solution, level):
        if self.task.submit(solution, level):
            print('Correct solution for level{}: {}'.format(level,solution))
            self._write_answer(solution, level)
        else:
            print('Wrong solution for level{}: {}'.format(level,solution))
            self._write_guess(solution, level)

    def _create_dirs(self):
        makedirs(path.join(*ANSWER_BASE_PATH_TEMPLATE.split(path.sep)[:-1]).format(year=self.year, day=self.day), exist_ok=True)
        makedirs(path.join(*GUESS_BASE_PATH_TEMPLATE.split(path.sep)[:-1]).format(year=self.year, day=self.day), exist_ok=True)

    def _write_answer(self, guess, level):
        with open(ANSWER_BASE_PATH_TEMPLATE.format(year=self.year,day=self.day,level=level), 'w') as f:
            f.write(guess)
            f.write('\n')

    def _read_answer(self, level):
        try:
            with open(ANSWER_BASE_PATH_TEMPLATE.format(year=self.year,day=self.day,level=level), 'r') as f:
                return f.readlines()[0]
        except:
            return None

    def _write_guess(self, guess, level):
        with open(GUESS_BASE_PATH_TEMPLATE.format(year=self.year,day=self.day,level=level), 'a+') as f:
            f.write(guess)
            f.write('\n')

    def _read_guess(self, level):
        try:
            with open(GUESS_BASE_PATH_TEMPLATE.format(year=self.year,day=self.day,level=level), 'r') as f:
                return f.readlines()
        except:
            return []

    @abstractmethod
    def level1(self, inp):
        raise NotImplementedError('Implement level1 for {}/{}'.format(self.year, self.day))
    
    @abstractmethod
    def level2(self, inp):
        raise NotImplementedError('Implement level2 for {}/{}'.format(self.year, self.day))