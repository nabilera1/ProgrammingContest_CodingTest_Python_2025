from kit import *

def small(r):
    n = r.randint(1, 9)
    return J([n, [r.randint(1, 8) for _ in range(n)]])
def cases():
    r = Random(1202)
    yield 0, "1\n5"
    yield 0, J([2000, [r.randint(1, 10**6) for _ in range(2000)]])
    yield 0, J([2000, [3] * 2000])
    yield 1, J([100000, [r.randint(1, 10**6) for _ in range(100000)]])
    yield 1, J([100000, list(range(1, 100001))])
    yield 1, J([100000, [i // 10 * 10 + r.randint(1, 9) for i in range(100000)]])
def brute(t):
    a = list(map(int, t.split()))[1:]; n = len(a); b = 0
    for m in range(1 << n):
        s = [a[i] for i in range(n) if m >> i & 1]
        if len(s) > b and all(x < y for x, y in zip(s, s[1:])): b = len(s)
    return str(b)
