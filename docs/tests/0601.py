from kit import *

def make(r, n, a, b):
    s = set()
    while len(s) < n: s.add("".join(r.choice("abcdefgh") for _ in range(r.randint(1, 10 if n > 9 else 3))))
    s = sorted(s); r.shuffle(s)
    return J([n] + [[x, r.randint(0, a), r.randint(0, b)] for x in s])
def small(r):
    return make(r, r.randint(1, 6), 2, 2)
def cases():
    r = Random(601)
    yield 0, "1\na 0 0"
    yield 0, make(r, 1000, 3, 10)
    yield 0, make(r, 100000, 13, 100000)
    yield 0, make(r, 100000, 1, 3)
def brute(t):
    v = t.split()[1:]; p = [(v[i], int(v[i + 1]), int(v[i + 2])) for i in range(0, len(v), 3)]
    p.sort(key=lambda x: x[0]); p.sort(key=lambda x: x[2]); p.sort(key=lambda x: x[1], reverse=True)
    return "\n".join(x[0] for x in p)
