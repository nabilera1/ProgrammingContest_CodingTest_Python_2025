from kit import *

def make(r, n, m, w):
    s, t = r.sample(range(1, n + 1), 2)
    return J([[n, m, s, t]] + [[r.randint(1, n), r.randint(1, n), r.randint(1, w)] for _ in range(m)])
def small(r):
    return make(r, r.randint(2, 6), r.randint(1, 9), 9)
def cases():
    r = Random(1301)
    yield 0, "2 1 1 2\n1 2 1"
    yield 0, "3 1 1 3\n1 2 1"
    yield 0, make(r, 20000, 60000, 1)
    yield 1, make(r, 20000, 100000, 10000)
    yield 1, J([[20000, 20000 - 1 + 60000, 1, 20000]] + [[i, i + 1, 1] for i in range(1, 20000)] + [[a, a + r.randint(2, 50) if a < 19950 else a, 10000] for a in (r.randint(1, 20000) for _ in range(60000))])
def brute(t):
    v = list(map(int, t.split())); n, m, s, e = v[:4]; d = [10**9] * (n + 1); d[s] = 0
    for _ in range(n):
        for i in range(4, len(v), 3):
            a, b, w = v[i:i + 3]; d[a] = min(d[a], d[b] + w); d[b] = min(d[b], d[a] + w)
    return str(d[e] if d[e] < 10**9 else -1)
