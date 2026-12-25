from kit import *

def small(r):
    n = r.randint(1, 6)
    return J([[n, r.randint(1, n), r.randint(1, n)]])
def cases():
    r = Random(302)
    yield 0, "1 1 1"
    for n in (5, 6, 499, 500):
        yield 0, J([[n, r.randint(1, n), r.randint(1, n)]])
    yield 0, "500 2 1"
    yield 1, "1000000000 2 1"
    yield 1, "1000000000 500000000 500000001"
    yield 1, "999999999 500000000 500000000"
    for _ in range(4):
        n = r.randint(10**8, 10**9); yield 1, J([[n, r.randint(1, n), r.randint(1, n)]])
def brute(t):
    n, R, C = map(int, t.split()); g = [[0] * n for _ in range(n)]; r = 0; c = -1; dr, dc = 0, 1
    for i in range(1, n * n + 1):
        a, b = r + dr, c + dc
        if not (0 <= a < n and 0 <= b < n and g[a][b] == 0): dr, dc = dc, -dr; a, b = r + dr, c + dc
        r, c = a, b; g[r][c] = i
    return str(g[R - 1][C - 1])
