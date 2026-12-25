from kit import *

def make(r, n, d, p):
    return J([n] + [[r.randint(1, d), r.randint(1, p)] for _ in range(n)])
def small(r):
    return make(r, r.randint(1, 7), 4, 9)
def cases():
    r = Random(703)
    yield 0, "1\n1 1"
    yield 0, make(r, 1000, 300, 10**6)
    yield 0, make(r, 1000, 5000, 100)
    yield 1, make(r, 100000, 100000, 10**6)
    yield 1, make(r, 100000, 1, 10**6)
def brute(t):
    v = list(map(int, t.split()))[1:]; p = list(zip(v[::2], v[1::2])); b = 0
    for m in range(1 << len(p)):
        q = sorted(p[i] for i in range(len(p)) if m >> i & 1)
        if all(d > i for i, (d, _) in enumerate(q)): b = max(b, sum(x for _, x in q))
    return str(b)
