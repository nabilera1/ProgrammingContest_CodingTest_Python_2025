from kit import *

def small(r):
    n = r.randint(1, 9)
    return J([[n, r.randint(1, 4)], [r.randint(1, 5) for _ in range(n)]])
def cases():
    r = Random(202)
    yield 0, "1 1\n5"
    yield 0, J([[2000, 50], [r.randint(1, 80) for _ in range(2000)]])
    yield 1, J([[100000, 50000], [r.randint(1, 70000) for _ in range(100000)]])
    yield 1, J([[100000, 30000], [i % 30000 + 1 for i in range(100000)]])
    yield 1, J([[100000, 1], [r.randint(1, 3) for _ in range(100000)]])
def brute(t):
    v = t.split(); k = int(v[1]); q = []; h = 0
    for x in v[2:]:
        if x in q: h += 1; q.remove(x)
        q.insert(0, x); q = q[:k]
    return f"{h}\n" + " ".join(q)
