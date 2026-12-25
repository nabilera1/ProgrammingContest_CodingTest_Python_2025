from kit import *

def small(r):
    n = r.randint(1, 7); return J([[n, r.randint(1, n * n)]])
def cases():
    yield 0, "1 1"
    yield 0, "500 250000"
    yield 0, "500 123456"
    yield 1, "50000 1250000000"
    yield 1, "50000 2500000000"
    yield 1, "49999 7654321"
def brute(t):
    n, k = map(int, t.split())
    return str(sorted(i * j for i in range(1, n + 1) for j in range(1, n + 1))[k - 1])
