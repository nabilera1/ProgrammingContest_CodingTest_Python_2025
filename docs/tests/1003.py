from kit import *

def make(r, a, b, w):
    p = [(i, j) for i in range(a) for j in range(b) if (i, j) not in ((0, 0), (a - 1, b - 1))]
    s = set(r.sample(p, min(len(p), w)))
    return J([[a, b]] + ["".join("#" if (i, j) in s else "." for j in range(b)) for i in range(a)])
def small(r):
    a, b = r.randint(1, 4), r.randint(1, 4); return make(r, a, b, r.randint(0, a * b))
def cases():
    r = Random(1003)
    yield 0, "1 1\n."
    yield 0, make(r, 5, 4, 9)
    yield 0, make(r, 100, 100, 10)
    yield 0, "3 4\n....\n####\n...."
    yield 1, make(r, 300, 300, 30000)
    yield 1, make(r, 300, 300, 38000)
    yield 1, J([[299, 300]] + ["." * 300 if i % 2 == 0 else ("#" * 299 + "." if i % 4 == 1 else "." + "#" * 299) for i in range(299)])
def brute(t):
    v = t.split(); R, C = int(v[0]), int(v[1]); g = v[2:]; best = []
    def bfs(k):
        s = {(0, 0)}; f = {(0, 0)}; d = 1
        while f:
            if (R - 1, C - 1) in f: return d
            f = {(x, y) for i, j in f for x, y in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)) if 0 <= x < R and 0 <= y < C and (g[x][y] == "." or (x, y) == k)} - s
            s |= f; d += 1
        return 10**9
    b = min(bfs(k) for k in [None] + [(i, j) for i in range(R) for j in range(C) if g[i][j] == "#"])
    return str(b if b < 10**9 else -1)
