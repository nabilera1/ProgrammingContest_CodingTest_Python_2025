from kit import *

def small(r):
    n = r.randint(1, 9)
    return J([n, [r.randint(0, 20) for _ in range(n)]])
def cases():
    r = Random(1103)
    yield 0, "1\n0"
    yield 0, "2\n5 6"
    yield 0, J([15, [r.randint(0, 10000) for _ in range(15)]])
    yield 1, J([200000, [r.randint(0, 10000) for _ in range(200000)]])
    yield 1, J([200000, [10000] * 200000])
def brute(t):
    a = list(map(int, t.split()))[1:]; n = len(a)
    return str(max(sum(a[i] for i in range(n) if m >> i & 1) for m in range(1 << n) if not m & m >> 1 & m >> 2))
