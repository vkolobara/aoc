from common.solution import Solution
from collections import Counter

import numpy as np
import matplotlib.pyplot as plt
class Day(Solution):
    def __init__(self, cookie):
        super().__init__(2019, 8, cookie)

    def level1(self, inp):
        inp = [int(i) for i in inp[0].strip()]
        dim = 25*6
        cnts = []
        for chunk in chunks(inp, dim):
            cnts.append(Counter(chunk))
        min_layer = min(cnts, key=lambda x: x[0])
        return str(min_layer[1] * min_layer[2])


    def level2(self, inp):
        '''
        0 - black
        1 - white
        2 - transparent
        '''
        inp = [int(i) for i in inp[0].strip()]
        dim = 25*6
        layers = list(chunks(inp, dim))
        img = ''
        for i in range(dim):
            for layer in layers:
                if layer[i] == 1:
                    img += '#'
                    break
                elif layer[i] == 0:
                    img += ' '
                    break

        for chunk in chunks(img,25):
            print(chunk)

        pass

def chunks(lst, n):
    """Yield successive n-sized chunks from lst."""
    for i in range(0, len(lst), n):
        yield lst[i:i + n]