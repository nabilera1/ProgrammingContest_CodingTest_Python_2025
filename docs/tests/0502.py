from kit import *

def small(r):
    n = r.randint(1, 8)
    return J([n, [r.randint(-3, 3) for _ in range(n)]])
def cases():
    r = Random(502)
    yield 0, "1\n0"
    yield 0, J([2000, [r.randint(-50, 50) for _ in range(2000)]])
    yield 1, J([200000, [50] * 200000])
    yield 1, J([200000, [r.randint(-50, 50) for _ in range(200000)]])
    yield 1, J([200000, sorted((r.randint(-50, 49) for _ in range(199999)), reverse=True) + [50]])
def brute(t):
    a = list(map(int, t.split()))[1:]
    return " ".join(str(next((j - i for j in range(i, len(a)) if a[j] > a[i]), 0)) for i in range(len(a)))
