from kit import *

def small(r):
    n = r.randint(1, 8)
    return J([n, [r.randint(0, 9) for _ in range(n)]])
def cases():
    r = Random(602)
    yield 0, "1\n5"
    yield 0, J([2000, [r.randint(0, 10**6) for _ in range(2000)]])
    yield 1, J([200000, [r.randint(0, 10**6) for _ in range(200000)]])
    yield 1, J([200000, list(range(200000, 0, -1))])
    yield 1, J([200000, [7] * 200000])
def brute(t):
    a = list(map(int, t.split()))[1:]
    return str(sum(sorted(a[:i])[(i - 1) // 2] for i in range(1, len(a) + 1)))
