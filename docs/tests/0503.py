from kit import *

def small(r):
    n = r.randint(1, 8)
    return J([[n, r.randint(1, n)], [r.randint(1, 9) for _ in range(n)]])
def cases():
    r = Random(503)
    yield 0, "1 1\n7"
    yield 0, J([[2000, 100], [r.randint(1, 10**6) for _ in range(2000)]])
    yield 1, J([[200000, 100000], [r.randint(1, 10**6) for _ in range(200000)]])
    yield 1, J([[200000, 100000], list(range(1, 200001))])
    yield 1, J([[200000, 200000], list(range(200000, 0, -1))])
def brute(t):
    v = list(map(int, t.split())); k = v[1]; a = v[2:]
    return str(sum(min(a[max(0, i - k + 1):i + 1]) for i in range(len(a))))
