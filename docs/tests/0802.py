from kit import *

def make(r, n, c, m):
    return J([[n, c], r.sample(range(m + 1), n)])
def small(r):
    n = r.randint(2, 7); return make(r, n, r.randint(2, n), 20)
def cases():
    r = Random(802)
    yield 0, "2 2\n0 1"
    yield 0, make(r, 1000, 30, 1000)
    yield 1, make(r, 100000, 5000, 10**9)
    yield 1, make(r, 100000, 2, 10**9)
    yield 1, J([[100000, 100000], [i * 10000 for i in range(100000)]])
def brute(t):
    from itertools import combinations
    v = list(map(int, t.split())); c = v[1]
    return str(max(min(b - a for a, b in zip(p, p[1:])) for p in combinations(sorted(v[2:]), c)))
