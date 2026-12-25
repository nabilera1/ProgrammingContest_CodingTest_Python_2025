from kit import *

def small(r):
    n = r.randint(1, 7)
    return J([[n, r.randint(1, 3)]] + [r.choice(["a", "b", "ab", "ba"]) for _ in range(n)])
def names(r, m):
    return ["".join(r.choice("abcdefghij") for _ in range(r.randint(1, 10))) for _ in range(m)]
def cases():
    r = Random(201)
    yield 0, J([[1, 10], "solo"])
    p = names(r, 30); yield 0, J([[1000, 10]] + [r.choice(p) for _ in range(1000)])
    p = names(r, 40000); yield 1, J([[100000, 10]] + [r.choice(p) for _ in range(100000)])
    p = names(r, 5); yield 1, J([[100000, 10]] + [r.choice(p) for _ in range(100000)])
def brute(t):
    v = t.split(); k = int(v[1]); w = v[2:]
    s = sorted(set(w)); s.sort(key=lambda x: -w.count(x))
    return "\n".join(f"{x} {w.count(x)}" for x in s[:k])
