from kit import *

def make(r, a, b, q, k):
    rows = [[a, b, q, k]]
    for _ in range(q):
        x, y = sorted((r.randint(1, a), r.randint(1, a))); z, w = sorted((r.randint(1, b), r.randint(1, b)))
        rows.append([x, z, y, w])
    return J(rows)
def small(r):
    q = r.randint(1, 4); return make(r, r.randint(1, 4), r.randint(1, 4), q, r.randint(1, q))
def cases():
    r = Random(403)
    yield 0, "1 1 1 1\n1 1 1 1"
    yield 0, make(r, 50, 50, 50, 10)
    yield 1, make(r, 500, 500, 100000, 20000)
    yield 1, J([[500, 500, 100000, 100000]] + [[1, 1, 500, 500]] * 100000)
def brute(t):
    v = list(map(int, t.split())); R, C, q, k = v[:4]; g = [[0] * C for _ in range(R)]
    for i in range(q):
        a, b, c, d = v[4 + 4 * i:8 + 4 * i]
        for x in range(a - 1, c):
            for y in range(b - 1, d): g[x][y] += 1
    return str(sum(x >= k for row in g for x in row))
