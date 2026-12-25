from kit import *

def make(r, n, e, w):
    rows = [[i, r.randint(1, i - 1), r.randint(1, w)] for i in range(2, n + 1)] + [[r.randint(1, n), r.randint(1, n), r.randint(1, w)] for _ in range(e)]
    r.shuffle(rows); return J([[n, len(rows)]] + rows)
def small(r):
    return make(r, r.randint(1, 6), r.randint(0, 5), 9)
def cases():
    r = Random(1302)
    yield 0, "1 0"
    yield 0, make(r, 20, 10, 100)
    yield 0, make(r, 80, 40, 1000)
    yield 0, make(r, 80, 2900, 1000)
def brute(t):
    v = list(map(int, t.split())); n = v[0]; f = []
    for s in range(1, n + 1):
        d = [10**9] * (n + 1); d[s] = 0
        for _ in range(n):
            for i in range(2, len(v), 3):
                a, b, w = v[i:i + 3]; d[a] = min(d[a], d[b] + w); d[b] = min(d[b], d[a] + w)
        f.append(max(d[1:]))
    return f"{f.index(min(f)) + 1} {min(f)}"
