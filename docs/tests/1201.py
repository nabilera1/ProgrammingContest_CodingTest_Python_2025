from kit import *

def make(r, n, w, a, b):
    return J([[n, w]] + [[r.randint(1, a), r.randint(1, b)] for _ in range(n)])
def small(r):
    return make(r, r.randint(1, 6), r.randint(1, 15), 9, 9)
def cases():
    r = Random(1201)
    yield 0, "1 1\n2 5"
    yield 0, make(r, 15, 50, 20, 100)
    yield 0, make(r, 15, 10000, 2000, 10000)
    yield 1, make(r, 100, 10000, 500, 10000)
    yield 1, make(r, 100, 10000, 10000, 10000)
    yield 1, J([[100, 10000]] + [[100, 10000]] * 100)
def brute(t):
    v = list(map(int, t.split())); n, W = v[:2]; p = list(zip(v[2::2], v[3::2]))
    return str(max(sum(p[i][1] for i in range(n) if m >> i & 1) for m in range(1 << n) if sum(p[i][0] for i in range(n) if m >> i & 1) <= W))
