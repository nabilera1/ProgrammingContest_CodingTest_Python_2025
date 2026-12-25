from kit import *

def make(r, n, m, w):
    return J([[n, m]] + [[r.randint(1, n), r.randint(1, n), r.randint(1, w)] for _ in range(m)])
def small(r):
    n = r.randint(1, 5); return make(r, n, r.randint(0, 8), 9)
def cases():
    r = Random(1402)
    yield 0, "1 0"
    yield 0, "2 0"
    yield 0, make(r, 7, 14, 100)
    n = 20000
    yield 1, J([[n, 100000]] + [[i, r.randint(1, i - 1), r.randint(1, 10**6)] for i in range(2, n + 1)] + [[r.randint(1, n), r.randint(1, n), r.randint(1, 10**6)] for _ in range(100001 - n)])
    yield 1, make(r, 20000, 30000, 10)
def brute(t):
    from itertools import combinations
    v = list(map(int, t.split())); n = v[0]; e = [v[i:i + 3] for i in range(2, len(v), 3)]; best = 10**9
    for c in combinations(e, n - 1):
        g = list(range(n + 1))
        for a, b, _ in c: g = [g[a] if x == g[b] else x for x in g]
        if len(set(g[1:])) == 1: best = min(best, sum(x[2] for x in c))
    return str(best if best < 10**9 else -1)
