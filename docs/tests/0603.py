from kit import *

def make(r, n, m):
    rows = [n]
    for _ in range(n):
        a = r.randint(0, m - 1); rows.append([a, r.randint(a + 1, m)])
    return J(rows)
def small(r):
    return make(r, r.randint(1, 6), 8)
def cases():
    r = Random(603)
    yield 0, "1\n0 1"
    yield 0, make(r, 1000, 100)
    yield 1, make(r, 100000, 10**9)
    yield 1, J([100000] + [[i, i + 1] for i in range(100000)])
    yield 1, J([100000] + [[0, 10**9]] * 100000)
def brute(t):
    v = list(map(int, t.split()))[1:]; p = list(zip(v[::2], v[1::2]))
    return str(max(sum(s <= x < e for s, e in p) for x in {s for s, _ in p}))
