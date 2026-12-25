from kit import *

def make(r, n, m, w):
    rows = [n]
    for _ in range(n):
        a = r.randint(0, m - 1); rows.append([a, min(m, a + r.randint(1, w))])
    return J(rows)
def small(r):
    return make(r, r.randint(1, 7), 10, 7)
def cases():
    r = Random(701)
    yield 0, "1\n0 1"
    yield 0, make(r, 15, 40, 12)
    yield 0, make(r, 15, 100, 20)
    yield 1, make(r, 100000, 10**9, 10**5)
    yield 1, make(r, 100000, 1000, 1000)
    yield 1, J([100000] + [[i, i + 1] for i in range(100000, 0, -1)])
def brute(t):
    v = list(map(int, t.split()))[1:]; p = sorted(zip(v[::2], v[1::2])); b = 0
    for m in range(1 << len(p)):
        q = [p[i] for i in range(len(p)) if m >> i & 1]
        if all(q[i][1] <= q[i + 1][0] for i in range(len(q) - 1)): b = max(b, len(q))
    return str(b)
