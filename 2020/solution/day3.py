from util import Input

inp = Input(2020, 3)
xs = inp.get_row_data()

def traverse(xs, x, y):
    count = 0
    l = len(xs[0].strip())

    ix = 0

    for i in range(0, len(xs), y):
        row = xs[i].strip()
        if row[ix] == '#':
            count += 1
        ix = (ix + x) % l
        
    return count


print(traverse(xs, 3, 1))
print(
    traverse(xs, 1, 1)*
    traverse(xs, 3, 1)*
    traverse(xs, 5, 1)*
    traverse(xs, 7, 1)*
    traverse(xs, 1, 2)
)
