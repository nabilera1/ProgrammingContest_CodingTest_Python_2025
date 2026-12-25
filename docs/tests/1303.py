from kit import *

def make(r, n, m, k, w):
    return J([[n, m, k]] + [[r.randint(1, n), r.randint(1, n), r.randint(1, w)] for _ in range(m)])
def small(r):
    return make(r, r.randint(2, 5), r.randint(1, 9), r.randint(0, 2), 9)
def cases():
    r = Random(1303)
    yield 0, "2 1 0\n2 1 5"
    yield 0, make(r, 5000, 20000, 0, 100000)
    yield 1, make(r, 5000, 20000, 5, 100000)
    yield 1, make(r, 5000, 15000, 3, 100000)
    yield 1, J([[5000, 4999, 5]] + [[i, i + 1, i] for i in range(1, 5000)])
def brute(t):
    v = list(map(int, t.split())); n, m, k = v[:3]; e = [v[i:i + 3] for i in range(3, len(v), 3)]; best = [10**9]
    def go(x, seen, c):
        if x == n: best[0] = min(best[0], sum(sorted(c)[:max(0, len(c) - k)])); return
        for a, b, w in e:
            if a == x and b not in seen: go(b, seen | {b}, c + [w])
    go(1, {1}, []); return str(best[0] if best[0] < 10**9 else -1)
