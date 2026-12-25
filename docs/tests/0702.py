from kit import *

def small(r):
    n = r.randint(1, 5)
    return J([n, [r.randint(1, 9) for _ in range(n)]])
def cases():
    r = Random(702)
    yield 0, "1\n9"
    yield 0, J([2000, [r.randint(1, 10**6) for _ in range(2000)]])
    yield 1, J([100000, [r.randint(1, 10**6) for _ in range(100000)]])
    yield 1, J([100000, [1] * 100000])
def brute(t):
    from functools import lru_cache
    @lru_cache(None)
    def f(a):
        if len(a) == 1: return 0
        return min(a[i] + a[j] + f(tuple(sorted(a[:j] + a[j + 1:i] + a[i + 1:] + (a[i] + a[j],)))) for i in range(len(a)) for j in range(i))
    return str(f(tuple(sorted(map(int, t.split()[1:])))))
