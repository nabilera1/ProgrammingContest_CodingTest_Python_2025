from kit import *

def make(r, n, p):
    return J([n] + ["".join("#" if r.random() < p else "." for _ in range(n)) for _ in range(n)])
def small(r):
    return make(r, r.randint(1, 6), .12)
def cases():
    r = Random(903)
    yield 0, "1\n#"
    yield 0, make(r, 5, 0)
    yield 0, make(r, 4, .05)
    yield 1, make(r, 8, 0)
    yield 1, make(r, 9, .05)
    yield 1, make(r, 9, 0)
def brute(t):
    from itertools import permutations
    v = t.split(); n = int(v[0]); b = v[1:]
    return str(sum(all(b[i][p[i]] == "." for i in range(n)) and len({i + p[i] for i in range(n)}) == n == len({i - p[i] for i in range(n)}) for p in permutations(range(n))))
