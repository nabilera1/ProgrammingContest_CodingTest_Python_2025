from kit import *

def make(r, q, m):
    rows = [q]
    for _ in range(q):
        n = r.randint(0, m); rows.append([n, r.randint(0, n)])
    return J(rows)
def small(r):
    return make(r, r.randint(1, 3), 40)
def cases():
    r = Random(1503)
    yield 0, "1\n0 0"
    yield 0, make(r, 1000, 30)
    yield 1, make(r, 50000, 200000)
    yield 1, J([50000] + [[200000, 100000 - i] for i in range(50000)])
def brute(t):
    from math import comb
    v = list(map(int, t.split()))[1:]
    return "\n".join(str(comb(a, b) % 1000000007) for a, b in zip(v[::2], v[1::2]))
