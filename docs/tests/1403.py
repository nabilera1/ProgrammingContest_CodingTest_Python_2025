from kit import *

def make(r, n, m, bad=0):
    p = list(range(1, n + 1)); r.shuffle(p); rows = []
    while len(rows) < m and n > 1:
        a, b = sorted(r.sample(range(n), 2)); rows.append([p[a], p[b]])
    rows += [[p[r.randrange(n)], p[r.randrange(n)]] for _ in range(bad)]; r.shuffle(rows)
    return J([[n, len(rows)]] + rows)
def small(r):
    return make(r, r.randint(1, 6), r.randint(0, 7), r.randint(0, 1))
def cases():
    r = Random(1403)
    yield 0, "1 0"
    yield 0, "1 1\n1 1"
    yield 0, make(r, 50000, 100000)
    yield 0, make(r, 50000, 99000, 1000)
    yield 0, J([[50000, 49999]] + [[i + 1, i] for i in range(1, 50000)])
def brute(t):
    v = list(map(int, t.split())); n = v[0]; e = list(zip(v[2::2], v[3::2])); d = [1] * (n + 1)
    for _ in range(n + 1):
        ch = False
        for a, b in e:
            if d[b] < d[a] + 1: d[b] = d[a] + 1; ch = True
    return str(-1 if ch else max(d[1:]))
