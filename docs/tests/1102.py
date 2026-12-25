from kit import *

def make(r, a, b, m):
    return J([[a, b]] + [[r.randint(-m, m) for _ in range(b)] for _ in range(a)])
def small(r):
    return make(r, r.randint(1, 4), r.randint(1, 4), 9)
def cases():
    r = Random(1102)
    yield 0, "1 1\n-7"
    yield 0, make(r, 8, 8, 1000)
    yield 0, make(r, 1, 8, 10)
    yield 1, make(r, 500, 500, 1000)
    yield 1, J([[500, 500]] + [[-1000] * 500] * 500)
def brute(t):
    v = list(map(int, t.split())); R, C = v[:2]; g = v[2:]
    def f(i, j): return g[i * C + j] + (0 if (i, j) == (R - 1, C - 1) else max(f(x, y) for x, y in ((i + 1, j), (i, j + 1)) if x < R and y < C))
    return str(f(0, 0))
