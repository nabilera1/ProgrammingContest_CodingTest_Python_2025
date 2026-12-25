from kit import *

def make(r, n, q, near=10**9):
    return J([[n, q], [r.randint(max(1, i - near), i - 1) for i in range(2, n + 1)]] + [[r.randint(1, n), r.randint(1, n)] for _ in range(q)])
def small(r):
    return make(r, r.randint(2, 9), r.randint(1, 4), r.choice([1, 2, 9]))
def cases():
    r = Random(1603)
    yield 0, "2 1\n1\n1 2"
    yield 0, make(r, 1000, 1000)
    yield 0, make(r, 1000, 1000, 2)
    yield 1, make(r, 50000, 50000)
    yield 1, make(r, 50000, 50000, 1)
    yield 1, make(r, 50000, 50000, 3)
def brute(t):
    L = t.split("\n"); n = int(L[0].split()[0]); p = [0, 0] + list(map(int, L[1].split()))
    def path(x): return [x] + (path(p[x]) if x > 1 else [])
    return "\n".join(str(max(set(path(a)) & set(path(b)))) for a, b in (map(int, x.split()) for x in L[2:]))
