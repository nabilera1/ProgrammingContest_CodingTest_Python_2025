from kit import *

def make(r, n, w, near=10**9):
    p = list(range(1, n + 1)); r.shuffle(p)
    return J([n] + [[p[i], p[r.randint(max(0, i - near), i - 1)], r.randint(1, w)] for i in range(1, n)])
def small(r):
    return make(r, r.randint(1, 7), 9)
def cases():
    r = Random(1601)
    yield 0, "1"
    yield 0, "2\n1 2 10000"
    yield 0, make(r, 500, 10000)
    yield 1, make(r, 50000, 10000)
    yield 1, make(r, 50000, 10000, 1)
    yield 1, make(r, 50000, 10000, 5)
def brute(t):
    v = list(map(int, t.split())); n = v[0]; I = 10**9; d = [[I * (i != j) for j in range(n)] for i in range(n)]
    for i in range(1, len(v), 3): a, b, w = v[i] - 1, v[i + 1] - 1, v[i + 2]; d[a][b] = d[b][a] = w
    for k in range(n):
        for i in range(n):
            for j in range(n): d[i][j] = min(d[i][j], d[i][k] + d[k][j])
    return str(max(map(max, d)))
