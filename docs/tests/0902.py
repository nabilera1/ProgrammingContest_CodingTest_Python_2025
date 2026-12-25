from kit import *

def make(r, n, m):
    p = [[i, j] for i in range(1, n + 1) for j in range(1, i)]
    return J([[n, m]] + r.sample(p, m))
def small(r):
    n = r.randint(1, 6); return make(r, n, r.randint(0, n * (n - 1) // 2))
def cases():
    r = Random(902)
    yield 0, "1 0"
    yield 0, make(r, 6, 5)
    yield 1, make(r, 9, 8)
    yield 1, make(r, 9, 36)
    yield 1, make(r, 8, 3)
def brute(t):
    from itertools import permutations
    v = list(map(int, t.split())); n = v[0]; b = {frozenset(v[i:i + 2]) for i in range(2, len(v), 2)}
    return str(sum(all(frozenset(x) not in b for x in zip(p, p[1:])) for p in permutations(range(1, n + 1))))
