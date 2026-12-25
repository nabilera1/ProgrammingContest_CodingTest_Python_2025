from kit import *

def make(r, a, b, k):
    return J([[a, b, k]] + ["".join(r.choice("...OO#") for _ in range(b)) for _ in range(a)])
def small(r):
    return make(r, r.randint(1, 4), r.randint(1, 4), r.randint(1, 9))
def cases():
    r = Random(303)
    yield 0, "1 1 3\nO"
    for a in ((4, 6, 1), (50, 50, 2), (50, 7, 3)):
        yield 0, make(r, *a)
    for a in ((5, 5, 10**9), (12, 9, 999999999), (20, 20, 10**9 - 2), (50, 50, 10**9)):
        yield 1, make(r, *a)
def brute(t):
    v = t.split(); k = int(v[2]); g = [list(x) for x in v[3:]]
    for _ in range(k):
        g = [list(x) for x in zip(*g[::-1])]
        for _ in g:
            for i in range(len(g) - 1):
                for j in range(len(g[0])):
                    if g[i][j] == "O" and g[i + 1][j] == ".": g[i][j], g[i + 1][j] = ".", "O"
    return "\n".join("".join(x) for x in g)
