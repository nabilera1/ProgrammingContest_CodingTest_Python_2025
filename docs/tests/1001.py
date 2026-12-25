from kit import *

def make(r, a, b, p):
    return J([[a, b]] + ["".join("#" if r.random() < p else "." for _ in range(b)) for _ in range(a)])
def small(r):
    return make(r, r.randint(1, 5), r.randint(1, 5), .5)
def cases():
    r = Random(1001)
    yield 0, "1 1\n."
    yield 0, make(r, 30, 20, .4)
    yield 0, make(r, 500, 500, .55)
    yield 0, J([[500, 500]] + ["#" * 500] * 500)
    yield 0, J([[499, 500]] + ["#" * 500 if i % 2 == 0 else ("." * 499 + "#" if i % 4 == 1 else "#" + "." * 499) for i in range(499)])
def brute(t):
    v = t.split(); g = {(i, j): (i, j) for i, s in enumerate(v[2:]) for j, x in enumerate(s) if x == "#"}
    ch = True
    while ch:
        ch = False
        for (i, j) in g:
            m = min([g[i, j]] + [g[q] for q in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)) if q in g])
            if m != g[i, j]: g[i, j] = m; ch = True
    w = list(g.values()); return f"{len(set(w))} {max(map(w.count, w), default=0)}"
