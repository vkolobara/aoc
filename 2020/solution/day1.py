import numpy as np

from util import Input

n=2020

inp = Input(2020, 1)
data = inp.get_row_data()

xs = [int(x) for x in data]

visited = set()

for x in xs:
    diff = n-x

    if diff in visited:
        print(diff*x)
        break

    visited.add(x)


existing = {}


for i in range(len(xs)):
    x1 = xs[i]
    for j in range(i+1, len(xs), 1):
        x2 = xs[j]
        existing[n-x1-x2] = (x1,x2)

for x in xs:
    if x in existing.keys():
        print(x*np.prod(existing[x]))
        break