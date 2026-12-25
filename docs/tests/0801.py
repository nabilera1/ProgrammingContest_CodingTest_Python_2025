from kit import *

def small(r):
    n = r.randint(1, 4)
    return J([[n, r.randint(1, 15)], [r.randint(1, 20) for _ in range(n)]])
def cases():
    r = Random(801)
    yield 0, "1 2\n1"
    yield 0, J([[10000, 50000], [r.randint(1, 1000) for _ in range(10000)]])
    yield 1, J([[10000, 10**9], [r.randint(1, 10**9) for _ in range(10000)]])
    yield 1, J([[10000, 10000], [10**9] * 10000])
    yield 1, J([[1, 10**9], [10**9 - 1]])
def brute(t):
    v = list(map(int, t.split())); k = v[1]; a = v[2:]
    return str(max([L for L in range(1, max(a) + 1) if sum(x // L for x in a) >= k], default=0))
