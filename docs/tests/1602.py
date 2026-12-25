from kit import *

def make(r, n, q, m):
    rows = [[n, q], [r.randint(0, m) for _ in range(n)]]
    for _ in range(q):
        if r.random() < .5: rows.append([1, r.randint(1, n), r.randint(0, m)])
        else: a, b = sorted((r.randint(1, n), r.randint(1, n))); rows.append([2, a, b])
    return J(rows)
def small(r):
    return make(r, r.randint(1, 7), r.randint(1, 7), 9)
def cases():
    r = Random(1602)
    yield 0, "1 2\n5\n2 1 1\n1 1 0"
    yield 0, make(r, 1000, 1000, 10**9)
    yield 1, make(r, 50000, 50000, 10**9)
    yield 1, J([[50000, 50000], list(range(50000, 0, -1))] + [x for i in range(25000) for x in ([2, 1, 50000], [1, i + 1, 0])])
def brute(t):
    v = list(map(int, t.split())); n, q = v[:2]; a = v[2:2 + n]; s = 0
    for i in range(2 + n, len(v), 3):
        k, x, y = v[i:i + 3]
        if k == 1: a[x - 1] = y
        else: s += max(a[x - 1:y])
    return str(s)
