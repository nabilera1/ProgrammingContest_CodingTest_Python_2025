from kit import *

def small(r):
    n = r.randint(2, 7); k = r.randint(1, 5)
    return J([[n, k], [r.randint(1, 12) for _ in range(n)]])
def cases():
    r = Random(102)
    yield 0, J([[2, 1], [1, 1]])
    yield 0, J([[2000, 7], [r.randint(1, 10**9) for _ in range(2000)]])
    yield 0, J([[2000, 1000], [r.randint(1, 10**9) for _ in range(2000)]])
    yield 1, J([[100000, 13], [r.randint(1, 10**9) for _ in range(100000)]])
    yield 1, J([[100000, 1000], [500] * 100000])
def brute(t):
    v = list(map(int, t.split())); k = v[1]; a = v[2:]
    return str(sum((a[i] + a[j]) % k == 0 for i in range(len(a)) for j in range(i)))
