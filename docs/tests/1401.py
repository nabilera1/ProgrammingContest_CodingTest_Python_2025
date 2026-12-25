from kit import *

def make(r, n, q, p):
    rows = [[1, r.randint(1, n), r.randint(1, n)] if r.random() < p else [2, r.randint(1, n)] for _ in range(q - 1)]
    return J([[n, q]] + rows + [[2, r.randint(1, n)]])
def small(r):
    return make(r, r.randint(1, 6), r.randint(1, 8), .6)
def cases():
    r = Random(1401)
    yield 0, "1 1\n2 1"
    yield 0, make(r, 1000, 1000, .7)
    yield 1, make(r, 100000, 100000, .6)
    yield 1, J([[100000, 100000]] + [[1, i + 1, i] for i in range(1, 100000)] + [[2, 1]])
    yield 1, J([[100000, 100000]] + [[1, 1, i + 1] for i in range(1, 50000)] + [[2, i] for i in range(1, 50002)])
def brute(t):
    L = t.split("\n"); n = int(L[0].split()[0]); g = [{i} for i in range(n + 1)]; o = []
    for x in L[1:]:
        y = list(map(int, x.split()))
        if y[0] == 1:
            u = g[y[1]] | g[y[2]]
            for i in u: g[i] = u
        else: o.append(len(g[y[1]]))
    return "\n".join(map(str, o))
