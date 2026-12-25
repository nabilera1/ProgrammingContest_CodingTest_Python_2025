from kit import *

def make(r, a, b, n, p):
    g = [["#" if r.random() < p else "." for _ in range(b)] for _ in range(a)]; g[0][0] = "."
    return J([[a, b]] + ["".join(x) for x in g] + ["".join(r.choice("FFFLR") for _ in range(n))])
def small(r):
    return make(r, r.randint(1, 3), r.randint(1, 3), r.randint(1, 8), .2)
def cases():
    r = Random(301)
    yield 0, "1 1\n.\nFRFL"
    for a in ((5, 5, 50, .2), (100, 100, 100000, .1), (1, 100, 5000, 0), (100, 3, 100000, .05)):
        yield 0, make(r, *a)
def brute(t):
    v = t.split(); R, C = int(v[0]), int(v[1]); g = v[2:2 + R]; p = 0j; d = 1j; s = {p}
    for o in v[2 + R]:
        if o == "R": d *= -1j
        elif o == "L": d *= 1j
        else:
            q = p + d
            if 0 <= q.real < R and 0 <= q.imag < C and g[int(q.real)][int(q.imag)] == ".": p = q; s.add(p)
    return f"{len(s)} {int(p.real)} {int(p.imag)}"
