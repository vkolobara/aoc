from os import path, makedirs
import requests
from bs4 import BeautifulSoup
from time import sleep

BASE_URL = 'https://adventofcode.com/'
INPUT_PATH_TEMPLATE=path.join('input','{year}', '{day}')

class Task(object):
    def __init__(self, year, day, cookie):
        self.year = year
        self.day = day
        self.cookies = {"Cookie": cookie}
        self._create_dirs()
        self.input_path = path.join(INPUT_PATH_TEMPLATE.format(year=self.year, day=self.day), 'input')
        self.task_path = path.join(INPUT_PATH_TEMPLATE.format(year=self.year, day=self.day), 'task')
        print('Task 1: {}'.format(self.task1))
        print('Task 2: {}'.format(self.task2))

    def _create_dirs(self):
        makedirs(INPUT_PATH_TEMPLATE.format(year=self.year, day=self.day), exist_ok=True)

    @property
    def task1(self):
        return self._task(1)

    @property
    def task2(self):
        return self._task(2)

    def _task(self, level):
        if not path.isfile(self.task_path + str(level) + '.html'):
            r = requests.get(BASE_URL + '{year}/day/{day}'.format(year=self.year,day=self.day), cookies=self.cookies)
            soup = BeautifulSoup(r.text, 'html.parser')
            tasks = soup.findAll("article", {"class": "day-desc"})
            if level > len(tasks):
                return ''
            self._write_task_file(str(tasks[level-1]), level)
        return self._read_task_file(level)

    @property
    def input(self):
        if not path.isfile(self.input_path):
            print('Downloading input for {}/{}'.format(self.year, self.day))
            r = requests.get(BASE_URL + '{year}/day/{day}/input'.format(year=self.year, day=self.day), cookies = self.cookies)
            if r.status_code != 200:
                raise Exception('{}: {}'.format(r.status_code, r.text))
            self._write_input_file(r.text)
        else:
            print('Using cache for {}/{}'.format(self.year, self.day))    
        return self._read_input_file()

    def submit(self, solution, level):
        while True:
            data = {
                    'answer': solution,
                    'level': level
                }
            print('Submitting for {}: {}'.format(level, solution))
            r = requests.post(BASE_URL + '{year}/day/{day}/answer'.format(year=self.year, day=self.day), data=data, cookies=self.cookies)
            if r.status_code != 200:
                raise Exception('{}: {}'.format(r.status_code, r.text))
            soup = BeautifulSoup(r.text, 'html.parser')
            if 'left to wait' in r.text:
                print(soup.find('article'))
                sleep(5)
            else:
                break

        return 'complete it?' in r.text or soup.find('span', {'class': 'day-success'})

    def _write_task_file(self, data, level):
        with open(self.task_path + str(level) + '.html', 'w') as f:
            f.write(data)

    def _read_task_file(self, level):
        with open(self.task_path + str(level) + '.html', 'r') as f:
            return f.readlines()
        
    def _write_input_file(self, data):
        with open(self.input_path, 'w') as f:
            f.write(data)

    def _read_input_file(self):
        with open(self.input_path, 'r') as f:
            return list(map(lambda x: x.strip(),f.readlines()))
