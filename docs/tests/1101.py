from kit import *

def make(r, n, m):
    return J([[n, m], sorted(r.sample(range(1, n), m)) if m else ""])
def small(r):
    n = r.randint(1, 10); return make(r, n, r.randint(0, min(3, n - 1)))
def cases():
    r = Random(1101)
    yield 0, "1 0\n"
    yield 0, "20 0\n"
    yield 0, "8 3\n3 4 5"
    yield 1, make(r, 100000, 0)
    yield 1, make(r, 100000, 5000)
def brute(t):
    v = list(map(int, t.split())); n = v[0]; b = set(v[2:])
    def f(i): return 1 if i == n else sum(f(i + d) for d in (1, 2, 3) if i + d <= n and i + d not in b)
    return str(f(0) % 1000007)
