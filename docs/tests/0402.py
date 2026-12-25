from kit import *

def small(r):
    n = r.randint(1, 7)
    return J([[n, r.randint(1, 25)], [r.randint(1, 9) for _ in range(n)]])
def cases():
    r = Random(402)
    yield 0, "1 5\n4"
    yield 0, J([[2000, 50000], [r.randint(1, 100) for _ in range(2000)]])
    yield 1, J([[200000, 10**9], [r.randint(1, 10**6) for _ in range(200000)]])
    yield 1, J([[200000, 200000], [1] * 200000])
    yield 1, J([[200000, 10**12], [10**6] * 200000])
def brute(t):
    v = list(map(int, t.split())); n, s = v[:2]; a = v[2:]
    return str(min((j - i for i in range(n) for j in range(i + 1, n + 1) if sum(a[i:j]) >= s), default=0))
