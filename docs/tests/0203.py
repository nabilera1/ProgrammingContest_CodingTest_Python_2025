from kit import *

def make(r, n, q, m):
    rows = [[n, q], [r.randint(0, m) for _ in range(n)]]
    for _ in range(q):
        x, y = r.randint(0, m), r.randint(0, m)
        rows.append([min(x, y), max(x, y)])
    return J(rows)
def small(r):
    return make(r, r.randint(1, 6), r.randint(1, 3), 6)
def cases():
    r = Random(203)
    yield 0, make(r, 1, 1, 0)
    yield 0, make(r, 1000, 1000, 100)
    yield 1, make(r, 100000, 100000, 10**9)
    yield 1, make(r, 100000, 100000, 50)
def brute(t):
    v = list(map(int, t.split())); n, q = v[:2]; a = v[2:2 + n]; b = v[2 + n:]
    return "\n".join(str(sum(b[2 * i] <= x <= b[2 * i + 1] for x in a)) for i in range(q))
