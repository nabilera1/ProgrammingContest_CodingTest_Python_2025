from kit import *

def make(r, a, b, p, s):
    g = [["#" if r.random() < p else "." for _ in range(b)] for _ in range(a)]
    for _ in range(s): g[r.randrange(a)][r.randrange(b)] = "S"
    return J([[a, b]] + ["".join(x) for x in g])
def small(r):
    return make(r, r.randint(1, 5), r.randint(1, 5), .2, r.randint(1, 2))
def cases():
    r = Random(1002)
    yield 0, "1 1\nS"
    yield 0, "1 3\nS#."
    yield 0, make(r, 40, 50, .02, 3)
    yield 0, make(r, 500, 500, 0, 1)
    yield 0, make(r, 500, 500, 0, 50000)
    yield 0, J([[499, 500], "S" + "." * 499] + ["." * 500 if i % 2 == 0 else ("#" * 499 + "." if i % 4 == 1 else "." + "#" * 499) for i in range(1, 499)])
def brute(t):
    v = t.split(); g = v[2:]; s = {(i, j) for i, x in enumerate(g) for j, y in enumerate(x) if y == "S"}
    e = {(i, j) for i, x in enumerate(g) for j, y in enumerate(x) if y == "."}; k = 0
    while e:
        n = {(i, j) for i, j in e if {(i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)} & s}
        if not n: return "-1"
        s |= n; e -= n; k += 1
    return str(k)
