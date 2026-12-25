from kit import *

def make(r, n, q, m):
    rows = [[n, q], [r.randint(0, m) for _ in range(n)]]
    for _ in range(q):
        x, y = r.randint(1, n), r.randint(1, n); rows.append([min(x, y), max(x, y)])
    return J(rows)
def small(r):
    return make(r, r.randint(1, 6), r.randint(1, 3), 9)
def cases():
    r = Random(401)
    yield 0, "1 1\n5\n1 1"
    yield 0, make(r, 1000, 1000, 100)
    yield 1, make(r, 100000, 100000, 10**6)
    yield 1, J([[100000, 100000], [1] * 100000] + [[1, 100000]] * 100000)
def brute(t):
    v = list(map(int, t.split())); n, q = v[:2]; a = v[2:2 + n]; b = v[2 + n:]
    return "\n".join(str(sum(a[b[2 * i] - 1:b[2 * i + 1]])) for i in range(q))
