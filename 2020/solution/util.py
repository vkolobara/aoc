import datetime
import os

BASE_PATH = "."

f = open(f"{BASE_PATH}/token")
TOKEN = f.read()
f.close()

URL = "https://adventofcode.com"

now = datetime.datetime.now()

import requests
from pathlib import Path

class Input(object):
    def __init__(self, year=now.year, day=now.day):
        self.year = year
        self.day = day
        self.cookies = {"session": TOKEN}
        self._load_data()

    def _load_data(self):
        path = Path(os.path.join(BASE_PATH, str(self.year), str(self.day)))
        if not path.exists():
            response = requests.get(f"{URL}/{self.year}/day/{self.day}/input", cookies=self.cookies)
            response.raise_for_status()

            path.parent.mkdir(exist_ok=True)

            with open(path, 'w') as f:
                f.write(response.text.strip())

        with open(path) as f:
            self.data = f.read()

    def get_raw_data(self):
        return self.data

    def get_row_data(self):
        return self.data.splitlines()
    