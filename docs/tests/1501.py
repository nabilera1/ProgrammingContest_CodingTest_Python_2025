from kit import *

def small(r):
    a, b = sorted((r.randint(1, 60), r.randint(1, 60))); return f"{a} {b}"
def cases():
    for t in ("1 1", "1 2", "14 16", "1 1000", "997 997"): yield 0, t
    yield 1, "1 2000000"
    yield 1, "1000000 1999999"
def brute(t):
    a, b = map(int, t.split()); p = [x for x in range(max(a, 2), b + 1) if all(x % d for d in range(2, x))]
    return f"{len(p)} {sum(p)}"
