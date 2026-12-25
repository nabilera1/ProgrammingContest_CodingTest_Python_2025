from kit import *

def small(r):
    n = r.randint(2, 7)
    return J([n, [r.randint(1, 20) for _ in range(n)]])
def cases():
    r = Random(901)
    yield 0, "2\n1 1000000"
    yield 0, "2\n5 5"
    for m in (10, 1000, 10**6, 10**6):
        yield 0, J([16, [r.randint(1, m) for _ in range(16)]])
    yield 0, J([16, [2**i for i in range(16)]])
def brute(t):
    a = list(map(int, t.split()))[1:]; n = len(a)
    return str(min(abs(sum(a) - 2 * sum(a[i] for i in range(n) if m >> i & 1)) for m in range(1, 2**n - 1)))
