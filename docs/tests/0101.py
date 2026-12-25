from kit import *

def small(r):
    n = r.randint(1, 6)
    return J([n, [r.randint(0, 9) for _ in range(n)]])
def cases():
    r = Random(101)
    yield 0, J([1, [7]])
    for n in (5, 1000):
        yield 0, J([n, [r.randint(0, 100) for _ in range(n)]])
    yield 1, J([200000, [r.randint(0, 10**9) for _ in range(200000)]])
    yield 1, J([199999, [10**9] * 199998 + [10**9 - 1]])
def brute(t):
    a = list(map(int, t.split()))[1:]
    from fractions import Fraction
    m = Fraction(sum(a), len(a))
    return f"{max(a)} {min(a)} {len([x for x in a if x > m])}"
